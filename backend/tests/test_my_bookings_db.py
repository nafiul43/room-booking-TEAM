import sqlite3
from datetime import datetime, timedelta

import pytest

from roombooker import db

DAY = "2099-01-05"  # a Monday far in the future
PAST_DAY = "2000-01-03"  # a Monday far in the past


@pytest.fixture
def store(monkeypatch, tmp_path):
    target = tmp_path / "my_bookings.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{target}")
    db.start_store()
    return target


@pytest.fixture
def room(store):
    return db.create_room("Orchid", 8)


def at(clock: str, day: str = DAY) -> str:
    return f"{day}T{clock}"


def rows(target, sql, params=()):
    conn = sqlite3.connect(target)
    try:
        return conn.execute(sql, params).fetchall()
    finally:
        conn.close()


def index_sql(target) -> str:
    return rows(target, "SELECT sql FROM sqlite_master WHERE name = 'room_name_folded'")[0][0]


def hold_write(target):
    holder = sqlite3.connect(target, isolation_level=None)
    holder.execute("BEGIN IMMEDIATE")
    return holder


def release(holder):
    holder.execute("ROLLBACK")
    holder.close()


def test_an_older_database_is_upgraded_in_place_and_a_second_start_changes_nothing(
    monkeypatch, tmp_path
):
    target = tmp_path / "old.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{target}")
    db.init_db()  # the shape made by the earlier version
    db.init_booking_tables()
    old_room = db.create_room("Orchid", 8)
    old_booking = db.create_booking(old_room["id"], "Ann", at("10:00"), at("11:00"))
    assert "removed_at" not in index_sql(target)

    db.start_store()
    db.start_store()

    assert "removed_at" in index_sql(target)
    assert "removed_at" in [r[1] for r in rows(target, "PRAGMA table_info(room)")]
    assert rows(target, "SELECT id, name, capacity, removed_at FROM room") == [
        (old_room["id"], "Orchid", 8, None)
    ]
    assert rows(target, 'SELECT id, user_name, start, "end" FROM booking') == [
        (old_booking["id"], "Ann", at("10:00"), at("11:00"))
    ]
    assert len(rows(target, "SELECT * FROM booking_slot")) == 2


def test_a_fresh_database_gets_the_column_and_the_partial_index(store):
    assert [r[1] for r in rows(store, "PRAGMA table_info(room)")] == [
        "id",
        "name",
        "capacity",
        "removed_at",
    ]
    assert "removed_at" in index_sql(store)


def test_a_busy_write_turn_at_start_up_fails_loudly_and_keeps_the_old_index(
    monkeypatch, tmp_path
):
    target = tmp_path / "busy_start.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{target}")
    monkeypatch.setenv("BOOKING_BUSY_SECONDS", "0.2")
    db.init_db()
    db.init_booking_tables()
    holder = hold_write(target)
    try:
        with pytest.raises(db.StoreBusy):
            db.start_store()
    finally:
        release(holder)
    assert "removed_at" not in index_sql(target)
    assert "removed_at" not in [r[1] for r in rows(target, "PRAGMA table_info(room)")]


def test_my_bookings_ignore_capitals_and_edge_spaces_skip_ended_and_other_people_in_order(
    store, room
):
    other = db.create_room("Lily", 4)
    late = db.create_booking(room["id"], "Ann", at("14:00"), at("15:00"))
    early_b = db.create_booking(other["id"], "ann", at("09:00"), at("10:00"))
    early_a = db.create_booking(room["id"], "Ann", at("09:00"), at("09:30"))
    db.create_booking(room["id"], "Bob", at("12:00"), at("13:00"))
    db.create_booking(room["id"], "Ann", at("09:00", PAST_DAY), at("10:00", PAST_DAY))

    listed = db.list_bookings_for("  ANN ")

    assert [b["id"] for b in listed] == [early_b["id"], early_a["id"], late["id"]]
    first = listed[0]
    assert first == {
        "id": early_b["id"],
        "room_id": other["id"],
        "room_name": "Lily",
        "user_name": "ann",
        "start": at("09:00"),
        "end": at("10:00"),
    }
    assert db.list_bookings_for("Nobody") == []


def test_cancelling_deletes_the_booking_and_its_slots_so_the_half_hours_book_again(store, room):
    booking = db.create_booking(room["id"], "Ann", at("10:00"), at("11:00"))
    cancelled = db.cancel_booking(booking["id"], " ann ")
    assert cancelled["id"] == booking["id"] and cancelled["room_id"] == room["id"]
    assert rows(store, "SELECT * FROM booking") == []
    assert rows(store, "SELECT * FROM booking_slot") == []
    assert db.create_booking(room["id"], "Bob", at("10:00"), at("11:00"))["id"] > booking["id"]


def test_cancelling_a_missing_foreign_or_ended_booking_deletes_nothing_and_says_why(store, room):
    mine = db.create_booking(room["id"], "Ann", at("10:00"), at("11:00"))
    ended = db.create_booking(room["id"], "Ann", at("09:00", PAST_DAY), at("10:00", PAST_DAY))
    with pytest.raises(db.BookingNotFound):
        db.cancel_booking(99999, "Ann")
    with pytest.raises(db.NotYourBooking):
        db.cancel_booking(mine["id"], "Bob")
    with pytest.raises(db.NotYourBooking):  # the owner check comes before the ended check
        db.cancel_booking(ended["id"], "Bob")
    with pytest.raises(db.BookingEnded):
        db.cancel_booking(ended["id"], "Ann")
    assert [r[0] for r in rows(store, "SELECT id FROM booking ORDER BY id")] == [
        mine["id"],
        ended["id"],
    ]
    assert len(rows(store, "SELECT * FROM booking_slot")) == 2 + 2


def test_a_cancel_with_the_write_turn_held_raises_busy_and_changes_nothing(
    store, room, monkeypatch
):
    booking = db.create_booking(room["id"], "Ann", at("10:00"), at("11:00"))
    monkeypatch.setenv("BOOKING_BUSY_SECONDS", "0.2")
    holder = hold_write(store)
    try:
        with pytest.raises(db.StoreBusy):
            db.cancel_booking(booking["id"], "Ann")
    finally:
        release(holder)
    assert rows(store, "SELECT id FROM booking") == [(booking["id"],)]


def test_removing_a_room_cancels_what_has_not_ended_keeps_history_and_marks_it_removed(
    store, room
):
    now = datetime.now()
    stamp = "%Y-%m-%dT%H:%M"
    started = (now - timedelta(hours=1)).strftime(stamp)
    finishes = (now + timedelta(hours=1)).strftime(stamp)
    running = db.create_booking(room["id"], "Ann", started, finishes)
    db.create_booking(room["id"], "Bob", at("10:00"), at("11:00"))
    history = db.create_booking(room["id"], "Cy", at("09:00", PAST_DAY), at("10:00", PAST_DAY))
    other = db.create_room("Lily", 4)
    kept = db.create_booking(other["id"], "Ann", at("10:00"), at("11:00"))

    assert db.remove_room(room["id"]) == 2

    remaining = [r[0] for r in rows(store, "SELECT id FROM booking ORDER BY id")]
    assert remaining == [history["id"], kept["id"]] and running["id"] not in remaining
    assert len(rows(store, "SELECT * FROM booking_slot WHERE room_id = ?", (room["id"],))) == 2
    removed_at = rows(store, "SELECT removed_at FROM room WHERE id = ?", (room["id"],))[0][0]
    assert removed_at and datetime.strptime(removed_at, stamp)


def test_removing_a_missing_or_already_removed_room_removes_nothing(store, room):
    with pytest.raises(db.RoomNotFound):
        db.remove_room(99999)
    db.remove_room(room["id"])
    first_stamp = rows(store, "SELECT removed_at FROM room")[0][0]
    with pytest.raises(db.RoomNotFound):
        db.remove_room(room["id"])
    assert rows(store, "SELECT removed_at FROM room")[0][0] == first_stamp


def test_a_removed_room_is_left_out_everywhere_and_its_name_can_be_used_again(store, room):
    db.remove_room(room["id"])
    assert db.list_rooms() == []
    assert db.get_room(room["id"]) is None
    assert db.room_name_taken("orchid") is False
    again = db.create_room("Orchid", 6)
    assert again["id"] != room["id"]
    assert [r["id"] for r in db.list_rooms()] == [again["id"]]
    with pytest.raises(db.DuplicateRoomName):
        db.create_room("ORCHID", 2)


def test_a_booking_for_a_room_removed_a_moment_before_is_refused_inside_the_write_turn(
    store, room
):
    assert db.get_room(room["id"]) is not None  # the Api's look-first saw the room
    db.remove_room(room["id"])  # then the removal committed first
    with pytest.raises(db.RoomNotFound):
        db.create_booking(room["id"], "Ann", at("10:00"), at("11:00"))
    assert rows(store, "SELECT * FROM booking") == []
    assert rows(store, "SELECT * FROM booking_slot") == []


def test_a_removal_with_the_write_turn_held_raises_busy_and_changes_nothing(
    store, room, monkeypatch
):
    booking = db.create_booking(room["id"], "Ann", at("10:00"), at("11:00"))
    monkeypatch.setenv("BOOKING_BUSY_SECONDS", "0.2")
    holder = hold_write(store)
    try:
        with pytest.raises(db.StoreBusy):
            db.remove_room(room["id"])
    finally:
        release(holder)
    assert rows(store, "SELECT id FROM booking") == [(booking["id"],)]
    assert rows(store, "SELECT removed_at FROM room") == [(None,)]


def test_a_removal_that_fails_after_the_booking_delete_leaves_everything_unchanged(store, room):
    booking = db.create_booking(room["id"], "Ann", at("10:00"), at("11:00"))
    conn = sqlite3.connect(store)
    conn.execute(
        "CREATE TRIGGER force_failure BEFORE UPDATE ON room "
        "BEGIN SELECT RAISE(ABORT, 'forced failure'); END"
    )
    conn.commit()
    conn.close()
    with pytest.raises(sqlite3.DatabaseError):
        db.remove_room(room["id"])
    assert rows(store, "SELECT id FROM booking") == [(booking["id"],)]
    assert len(rows(store, "SELECT * FROM booking_slot")) == 2
    assert rows(store, "SELECT removed_at FROM room") == [(None,)]


def test_upcoming_bookings_counts_bookings_not_yet_ended_from_all_people(store, room):
    other = db.create_room("Lily", 4)
    db.create_booking(room["id"], "Ann", at("10:00"), at("11:00"))
    db.create_booking(room["id"], "Bob", at("12:00"), at("13:00"))
    db.create_booking(room["id"], "Cy", at("09:00", PAST_DAY), at("10:00", PAST_DAY))
    counts = {r["name"]: r["upcoming_bookings"] for r in db.list_rooms(counts=True)}
    assert counts == {"Lily": 0, "Orchid": 2}
    assert other["id"] and "upcoming_bookings" not in db.list_rooms()[0]
