import logging
import sqlite3
import threading

import pytest
from fastapi.testclient import TestClient

from roombooker import db
from roombooker.api import create_app

DAY = "2099-01-05"  # a Monday far in the future
SATURDAY = "2099-01-03"
PAST_DAY = "2000-01-03"  # a Monday far in the past
ASK = "Start and end must be local times like 2026-12-21T10:00."
ANN = {"X-User": "Ann"}


@pytest.fixture
def database(monkeypatch, tmp_path):
    target = tmp_path / "api.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{target}")
    return target


@pytest.fixture
def client(database):
    with TestClient(create_app()) as test_client:  # the context runs the start-up step
        yield test_client


@pytest.fixture
def room(client):
    return client.post("/api/v1/rooms", json={"name": "Orchid", "capacity": 8}).json()


def book(client, room_id, start, end, headers=ANN):
    return client.post(
        "/api/v1/bookings", json={"room_id": room_id, "start": start, "end": end}, headers=headers
    )


def count_bookings(database) -> int:
    conn = sqlite3.connect(database)
    try:
        return conn.execute("SELECT COUNT(*) FROM booking").fetchone()[0]
    finally:
        conn.close()


def refused(client, database, status, detail, **parts):
    """Post a booking with these fields changed (Ellipsis drops a field) and expect a refusal."""
    body = {"start": f"{DAY}T10:00", "end": f"{DAY}T11:00"}
    body.update(parts)
    body = {key: value for key, value in body.items() if value is not Ellipsis}
    response = client.post("/api/v1/bookings", json=body, headers=ANN)
    assert response.status_code == status, body
    assert response.json() == {"detail": detail}, body
    assert count_bookings(database) == 0


def test_a_booking_without_a_usable_name_is_refused(client, database, room):
    body = {"room_id": room["id"], "start": f"{DAY}T10:00", "end": f"{DAY}T11:00"}
    for headers in [{}, {"X-User": "   "}, {"X-User": "%E4%"}]:
        response = client.post("/api/v1/bookings", json=body, headers=headers)
        assert response.status_code == 400
        assert response.json() == {"detail": "Enter your name first."}
    assert count_bookings(database) == 0


def test_the_room_must_be_given_as_a_whole_number_and_must_exist(client, database, room):
    for bad in [None, "1", 1.5, True, [1]]:
        refused(client, database, 400, "Choose a room.", room_id=bad)
    refused(client, database, 400, "Choose a room.", room_id=Ellipsis)
    refused(client, database, 404, "Room not found.", room_id=room["id"] + 99)


def test_times_must_be_local_iso_text_with_no_time_zone(client, database, room):
    rid = room["id"]
    for bad in [
        Ellipsis,
        None,
        7,
        "tomorrow",
        f"{DAY} 10:00",
        f"{DAY}T10:00Z",
        f"{DAY}T10:00+02:00",
        f"{DAY}T10:00:30",
    ]:
        refused(client, database, 400, ASK, room_id=rid, start=bad)
        refused(client, database, 400, ASK, room_id=rid, end=bad)


def test_seconds_of_zero_are_accepted_and_saved_without_them(client, room):
    response = book(client, room["id"], f"{DAY}T10:00:00", f"{DAY}T10:30")
    assert response.status_code == 201
    assert response.json()["start"] == f"{DAY}T10:00"


def test_a_booking_must_stay_on_one_weekday_between_eight_and_six(client, database, room):
    rid = room["id"]
    same_day = "A booking must start and end on the same day."
    hours = "Rooms can be booked Monday to Friday, 08:00 to 18:00."
    sat = SATURDAY
    refused(client, database, 400, same_day, room_id=rid, start=f"{DAY}T17:00", end="2099-01-06T09:00")
    refused(client, database, 400, hours, room_id=rid, start=f"{sat}T10:00", end=f"{sat}T11:00")
    refused(client, database, 400, hours, room_id=rid, start=f"{DAY}T07:30", end=f"{DAY}T09:00")
    refused(client, database, 400, hours, room_id=rid, start=f"{DAY}T17:00", end=f"{DAY}T18:30")
    # 08:00 to 18:00 is allowed
    assert book(client, rid, f"{DAY}T08:00", f"{DAY}T18:00").status_code == 201


def test_times_must_be_on_the_hour_or_half_hour(client, database, room):
    message = "Times must be on the hour or half hour."
    refused(client, database, 400, message, room_id=room["id"], start=f"{DAY}T10:15")
    refused(client, database, 400, message, room_id=room["id"], end=f"{DAY}T11:45")


def test_the_end_must_be_after_the_start_and_the_start_not_in_the_past(client, database, room):
    after = "The end must be after the start."
    rid = room["id"]
    refused(client, database, 400, after, room_id=rid, start=f"{DAY}T11:00", end=f"{DAY}T11:00")
    refused(client, database, 400, after, room_id=rid, start=f"{DAY}T11:00", end=f"{DAY}T10:00")
    refused(
        client,
        database,
        400,
        "The start is in the past.",
        room_id=room["id"],
        start=f"{PAST_DAY}T10:00",
        end=f"{PAST_DAY}T11:00",
    )


def test_quote_characters_in_values_are_a_plain_refusal(client, database, room):
    nasty = f"{DAY}T10:00'; DROP TABLE booking; --"
    refused(client, database, 400, ASK, room_id=room["id"], start=nasty)
    response = client.post(
        "/api/v1/bookings",
        json={"room_id": room["id"], "start": f"{DAY}T10:00", "end": f"{DAY}T10:30"},
        headers={"X-User": "O'Brien%22%3B%20DROP%20TABLE%20booking%3B%20--"},
    )
    assert response.status_code == 201
    assert response.json()["user_name"] == "O'Brien\"; DROP TABLE booking; --"


def test_a_valid_booking_answers_201_with_the_booking(client, database, room):
    response = book(client, room["id"], f"{DAY}T10:00", f"{DAY}T11:00", {"X-User": " Ann "})
    assert response.status_code == 201
    saved = response.json()
    assert isinstance(saved.pop("id"), int)
    assert saved == {
        "room_id": room["id"],
        "room_name": "Orchid",
        "user_name": "Ann",
        "start": f"{DAY}T10:00",
        "end": f"{DAY}T11:00",
    }
    assert count_bookings(database) == 1


def test_an_overlap_is_409_with_the_taken_time_and_no_name_and_touching_is_fine(
    client, database, room
):
    assert book(client, room["id"], f"{DAY}T10:00", f"{DAY}T11:00").status_code == 201
    response = book(client, room["id"], f"{DAY}T10:30", f"{DAY}T11:30", {"X-User": "Bob"})
    assert response.status_code == 409
    assert response.json() == {
        "detail": "Orchid is already booked from 10:00 to 11:00 on Mon 5 Jan."
    }
    assert "Ann" not in response.text
    assert count_bookings(database) == 1
    assert book(client, room["id"], f"{DAY}T11:00", f"{DAY}T12:00", {"X-User": "Bob"}).status_code == 201


def test_a_clash_that_vanished_before_it_was_read_still_answers_409(client, room, monkeypatch):
    def vanished(*args, **kwargs):
        raise db.BookingOverlap(None, None)

    monkeypatch.setattr(db, "create_booking", vanished)
    response = book(client, room["id"], f"{DAY}T10:00", f"{DAY}T11:00")
    assert response.status_code == 409
    assert response.json() == {"detail": "Orchid was just booked at that time. Please try again."}


def test_two_parallel_overlapping_requests_save_exactly_one(client, database, room):
    statuses = []
    barrier = threading.Barrier(2)

    def post(name):
        barrier.wait()
        statuses.append(
            book(client, room["id"], f"{DAY}T14:00", f"{DAY}T15:00", {"X-User": name}).status_code
        )

    threads = [threading.Thread(target=post, args=(name,)) for name in ("Ann", "Bob")]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert sorted(statuses) == [201, 409]
    assert count_bookings(database) == 1


def test_a_held_write_answers_503_and_logs_the_room(client, database, room, monkeypatch, caplog):
    monkeypatch.setenv("BOOKING_BUSY_SECONDS", "0.2")
    holder = sqlite3.connect(database, isolation_level=None)
    try:
        holder.execute("BEGIN IMMEDIATE")
        with caplog.at_level(logging.WARNING, logger="roombooker"):
            response = book(client, room["id"], f"{DAY}T10:00", f"{DAY}T11:00")
    finally:
        holder.execute("ROLLBACK")
        holder.close()
    assert response.status_code == 503
    assert response.json() == {"detail": "The system is busy. Please try again."}
    lines = [r.getMessage() for r in caplog.records if "busy" in r.getMessage().lower()]
    assert len(lines) == 1 and f"room {room['id']}" in lines[0]
    assert count_bookings(database) == 0
