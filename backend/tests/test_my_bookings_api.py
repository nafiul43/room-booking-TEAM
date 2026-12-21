import logging
import sqlite3

import pytest
from fastapi.testclient import TestClient

from roombooker import db
from roombooker.api import create_app

DAY = "2099-01-05"  # a Monday far in the future
PAST_DAY = "2000-01-03"  # a Monday far in the past
ANN = {"X-User": "Ann"}
BOB = {"X-User": "Bob"}
BUSY = {"detail": "The system is busy. Please try again."}


@pytest.fixture
def database(monkeypatch, tmp_path):
    target = tmp_path / "my_api.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{target}")
    return target


@pytest.fixture
def client(database):
    with TestClient(create_app()) as test_client:
        yield test_client


@pytest.fixture
def room(client):
    return client.post("/api/v1/rooms", json={"name": "Orchid", "capacity": 8}).json()


def book(client, room_id, start, end, headers=ANN):
    body = {"room_id": room_id, "start": f"{DAY}T{start}", "end": f"{DAY}T{end}"}
    return client.post("/api/v1/bookings", json=body, headers=headers)


def count(database, table="booking") -> int:
    conn = sqlite3.connect(database)
    try:
        return conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    finally:
        conn.close()


def history(database, room_id):
    """A booking that has already ended, put in by hand because the API refuses past starts."""
    conn = sqlite3.connect(database)
    try:
        cursor = conn.execute(
            'INSERT INTO booking (room_id, user_name, start, "end") VALUES (?, ?, ?, ?)',
            (room_id, "Ann", f"{PAST_DAY}T09:00", f"{PAST_DAY}T10:00"),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def hold_write(database):
    holder = sqlite3.connect(database, isolation_level=None)
    holder.execute("BEGIN IMMEDIATE")
    return holder


def release(holder):
    holder.execute("ROLLBACK")
    holder.close()


def test_listing_and_cancelling_need_a_usable_name(client, database, room):
    booking = book(client, room["id"], "10:00", "11:00").json()
    for headers in [{}, {"X-User": "   "}, {"X-User": "%E4%"}]:
        listed = client.get("/api/v1/bookings", headers=headers)
        cancelled = client.delete(f"/api/v1/bookings/{booking['id']}", headers=headers)
        for response in (listed, cancelled):
            assert response.status_code == 400
            assert response.json() == {"detail": "Enter your name first."}
    assert count(database) == 1


def test_a_cancel_id_that_is_not_a_whole_number_or_has_no_booking_is_404(client, database, room):
    book(client, room["id"], "10:00", "11:00")
    for bad in ["abc", "1.5", "-1", "99999", "9" * 30, "1%27%20OR%20%271"]:
        response = client.delete(f"/api/v1/bookings/{bad}", headers=ANN)
        assert response.status_code == 404, bad
        assert response.json() == {"detail": "Booking not found."}, bad
    assert count(database) == 1


def test_another_persons_booking_is_403_and_the_owner_check_comes_before_the_ended_check(
    client, database, room
):
    mine = book(client, room["id"], "10:00", "11:00").json()
    ended = history(database, room["id"])
    response = client.delete(f"/api/v1/bookings/{mine['id']}", headers=BOB)
    assert response.status_code == 403
    assert response.json() == {"detail": "You can only cancel your own bookings."}
    response = client.delete(f"/api/v1/bookings/{ended}", headers=BOB)
    assert response.status_code == 403
    assert count(database) == 2


def test_an_ended_booking_of_your_own_is_404_and_stays(client, database, room):
    ended = history(database, room["id"])
    response = client.delete(f"/api/v1/bookings/{ended}", headers=ANN)
    assert response.status_code == 404
    assert response.json() == {"detail": "That booking has already ended."}
    assert count(database) == 1


def test_quotes_and_sql_words_in_the_name_find_nothing_and_harm_nothing(client, database, room):
    mine = book(client, room["id"], "10:00", "11:00").json()
    nasty = {"X-User": "%27%3B%20DROP%20TABLE%20booking%3B%20--"}
    assert client.get("/api/v1/bookings", headers=nasty).json() == []
    response = client.delete(f"/api/v1/bookings/{mine['id']}", headers=nasty)
    assert response.status_code == 403
    assert count(database) == 1


def test_my_bookings_lists_only_mine_with_the_documented_fields_and_empty_is_200(
    client, database, room
):
    assert client.get("/api/v1/bookings", headers=ANN).json() == []
    mine = book(client, room["id"], "10:00", "11:00").json()
    book(client, room["id"], "12:00", "13:00", headers=BOB)
    history(database, room["id"])
    response = client.get("/api/v1/bookings", headers={"X-User": " ann "})
    assert response.status_code == 200
    assert response.json() == [
        {
            "id": mine["id"],
            "room_id": room["id"],
            "room_name": "Orchid",
            "user_name": "Ann",
            "start": f"{DAY}T10:00",
            "end": f"{DAY}T11:00",
        }
    ]


def test_cancelling_answers_204_logs_one_line_without_names_and_frees_the_half_hours(
    client, database, room, caplog
):
    booking = book(client, room["id"], "10:00", "11:00").json()
    with caplog.at_level(logging.INFO, logger="roombooker"):
        response = client.delete(f"/api/v1/bookings/{booking['id']}", headers=ANN)
    assert response.status_code == 204 and response.content == b""
    assert count(database) == 0 and count(database, "booking_slot") == 0
    assert book(client, room["id"], "10:00", "11:00", headers=BOB).status_code == 201
    lines = [r.getMessage() for r in caplog.records if "cancel" in r.getMessage().lower()]
    assert len(lines) == 1 and f"booking {booking['id']}" in lines[0]
    assert "Ann" not in lines[0]


def test_removing_a_room_answers_204_cancels_unended_bookings_keeps_history_and_logs(
    client, database, room, caplog
):
    book(client, room["id"], "10:00", "11:00")
    book(client, room["id"], "12:00", "13:00", headers=BOB)
    history(database, room["id"])
    with caplog.at_level(logging.INFO, logger="roombooker"):
        response = client.delete(f"/api/v1/rooms/{room['id']}", headers=ANN)
    assert response.status_code == 204 and response.content == b""
    assert count(database) == 1 and count(database, "booking_slot") == 0
    assert client.get("/api/v1/rooms").json() == []
    again = client.delete(f"/api/v1/rooms/{room['id']}")
    assert again.status_code == 404 and again.json() == {"detail": "Room not found."}
    lines = [r.getMessage() for r in caplog.records if "removed" in r.getMessage().lower()]
    assert len(lines) == 1 and f"room {room['id']}" in lines[0] and "2" in lines[0]
    assert "Ann" not in lines[0] and "Bob" not in lines[0]


def test_removing_a_room_that_is_missing_or_not_a_number_is_404(client, room):
    for bad in ["abc", "-3", "99999", "9" * 30]:
        response = client.delete(f"/api/v1/rooms/{bad}")
        assert response.status_code == 404, bad
        assert response.json() == {"detail": "Room not found."}, bad
    assert len(client.get("/api/v1/rooms").json()) == 1


def test_the_room_list_carries_only_a_count_of_upcoming_bookings(client, database, room):
    assert client.get("/api/v1/rooms").json() == [{**room, "upcoming_bookings": 0}]
    book(client, room["id"], "10:00", "11:00")
    book(client, room["id"], "12:00", "13:00", headers=BOB)
    history(database, room["id"])
    listed = client.get("/api/v1/rooms").json()
    assert listed == [{**room, "upcoming_bookings": 2}]


def test_booking_a_removed_room_is_404_room_not_found(client, database, room):
    client.delete(f"/api/v1/rooms/{room['id']}")
    response = book(client, room["id"], "10:00", "11:00")
    assert response.status_code == 404
    assert response.json() == {"detail": "Room not found."}
    assert count(database) == 0


def test_a_held_write_answers_503_on_cancel_and_remove_and_logs_the_ids(
    client, database, room, monkeypatch, caplog
):
    booking = book(client, room["id"], "10:00", "11:00").json()
    monkeypatch.setenv("BOOKING_BUSY_SECONDS", "0.2")
    holder = hold_write(database)
    try:
        with caplog.at_level(logging.WARNING, logger="roombooker"):
            cancel = client.delete(f"/api/v1/bookings/{booking['id']}", headers=ANN)
            remove = client.delete(f"/api/v1/rooms/{room['id']}")
    finally:
        release(holder)
    assert cancel.status_code == 503 and cancel.json() == BUSY
    assert remove.status_code == 503 and remove.json() == BUSY
    lines = [r.getMessage() for r in caplog.records if "busy" in r.getMessage().lower()]
    assert len(lines) == 2
    assert f"booking {booking['id']}" in lines[0] and f"room {room['id']}" in lines[1]
    assert count(database) == 1
    assert db.get_room(room["id"]) is not None
