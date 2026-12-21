import sqlite3

import pytest

from roombooker import db

DAY = "2099-01-05"  # a Monday far in the future


@pytest.fixture
def store(monkeypatch, tmp_path):
    target = tmp_path / "bookings.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{target}")
    db.start_store()
    return target


@pytest.fixture
def room(store):
    return db.create_room("Orchid", 8)


def at(clock: str) -> str:
    return f"{DAY}T{clock}"


def rows(target, sql, params=()):
    conn = sqlite3.connect(target)
    try:
        return conn.execute(sql, params).fetchall()
    finally:
        conn.close()


def test_start_store_creates_both_tables_twice_harmlessly_and_turns_foreign_keys_on(store):
    db.start_store()
    db.start_store()
    names = {row[0] for row in rows(store, "SELECT name FROM sqlite_master")}
    assert {"room", "booking", "booking_slot"} <= names
    columns = [row[1] for row in rows(store, "PRAGMA table_info(booking)")]
    assert columns == ["id", "room_id", "user_name", "start", "end"]
    columns = [row[1] for row in rows(store, "PRAGMA table_info(booking_slot)")]
    assert columns == ["room_id", "slot_start", "booking_id"]
    conn = db.connect()
    try:
        assert conn.execute("PRAGMA foreign_keys").fetchone()[0] == 1
    finally:
        conn.close()


def test_a_booking_is_saved_with_one_slot_per_half_hour_and_touching_ones_both_fit(store, room):
    first = db.create_booking(room["id"], "Ann", at("10:00"), at("11:00"))
    second = db.create_booking(room["id"], "Bob", at("11:00"), at("12:00"))
    assert first["room_id"] == room["id"] and first["user_name"] == "Ann"
    assert first["start"] == at("10:00") and first["end"] == at("11:00")
    assert second["id"] != first["id"]
    slots = rows(store, "SELECT slot_start, booking_id FROM booking_slot ORDER BY slot_start")
    assert slots == [
        (at("10:00"), first["id"]),
        (at("10:30"), first["id"]),
        (at("11:00"), second["id"]),
        (at("11:30"), second["id"]),
    ]


def test_an_overlapping_booking_is_refused_and_nothing_of_it_stays(store, room):
    first = db.create_booking(room["id"], "Ann", at("10:00"), at("11:00"))
    with pytest.raises(db.BookingOverlap) as refused:
        db.create_booking(room["id"], "Bob", at("10:30"), at("11:30"))
    assert refused.value.clash_start == at("10:00")
    assert refused.value.clash_end == at("11:00")
    assert rows(store, "SELECT id FROM booking") == [(first["id"],)]
    assert len(rows(store, "SELECT * FROM booking_slot")) == 2


def test_the_database_itself_refuses_two_slot_rows_for_one_room_and_half_hour(store, room):
    first = db.create_booking(room["id"], "Ann", at("10:00"), at("10:30"))
    conn = db.connect()
    try:
        # Straight into the database, bypassing create_booking: the unique pair must refuse it.
        cursor = conn.execute(
            'INSERT INTO booking (room_id, user_name, start, "end") VALUES (?, ?, ?, ?)',
            (room["id"], "Eve", at("10:00"), at("10:30")),
        )
        conn.commit()
        with pytest.raises(sqlite3.IntegrityError):
            conn.execute(
                "INSERT INTO booking_slot (room_id, slot_start, booking_id) VALUES (?, ?, ?)",
                (room["id"], at("10:00"), cursor.lastrowid),
            )
    finally:
        conn.close()
    assert first["id"] is not None


def test_deleting_a_booking_removes_its_slots_so_the_time_can_be_booked_again(store, room):
    first = db.create_booking(room["id"], "Ann", at("10:00"), at("11:00"))
    conn = db.connect()
    try:
        conn.execute("DELETE FROM booking WHERE id = ?", (first["id"],))
        conn.commit()
    finally:
        conn.close()
    assert rows(store, "SELECT * FROM booking_slot") == []
    again = db.create_booking(room["id"], "Bob", at("10:00"), at("11:00"))
    assert again["user_name"] == "Bob"


def test_a_room_that_still_has_a_booking_cannot_be_deleted(store, room):
    db.create_booking(room["id"], "Ann", at("10:00"), at("10:30"))
    conn = db.connect()
    try:
        with pytest.raises(sqlite3.IntegrityError):
            conn.execute("DELETE FROM room WHERE id = ?", (room["id"],))
    finally:
        conn.close()
    assert len(db.list_rooms()) == 1


def test_a_busy_database_raises_the_busy_error_after_the_short_wait(
    store, room, monkeypatch
):
    monkeypatch.setenv("BOOKING_BUSY_SECONDS", "0.2")
    holder = sqlite3.connect(store, isolation_level=None)
    try:
        holder.execute("BEGIN IMMEDIATE")
        with pytest.raises(db.StoreBusy):
            db.create_booking(room["id"], "Ann", at("10:00"), at("10:30"))
    finally:
        holder.execute("ROLLBACK")
        holder.close()
    assert rows(store, "SELECT * FROM booking") == []
    assert db.create_booking(room["id"], "Ann", at("10:00"), at("10:30"))["id"] >= 1


def test_quotes_and_sql_words_are_saved_and_read_back_unchanged(store, room):
    nasty = "O'Brien \"; DROP TABLE booking; --"
    booking = db.create_booking(room["id"], nasty, at("09:00"), at("09:30"))
    assert booking["user_name"] == nasty
    assert rows(store, "SELECT user_name FROM booking") == [(nasty,)]
    assert db.get_room(room["id"]) == room
    assert db.get_room(999) is None
