import sqlite3

import pytest

from roombooker import db


@pytest.fixture
def store(monkeypatch, tmp_path):
    target = tmp_path / "rooms.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{target}")
    db.init_db()
    return target


def test_init_db_creates_table_and_index_and_is_safe_to_repeat(store):
    db.init_db()
    db.init_db()
    conn = sqlite3.connect(store)
    try:
        names = {row[0] for row in conn.execute("SELECT name FROM sqlite_master")}
        columns = [row[1] for row in conn.execute("PRAGMA table_info(room)")]
    finally:
        conn.close()
    assert "room" in names
    assert columns == ["id", "name", "capacity"]
    assert len(names - {"room", "sqlite_sequence"}) == 1  # only the one unique index


def test_create_room_saves_trimmed_name_and_returns_id_name_capacity(store):
    room = db.create_room("  Orchid  ", 8)
    assert room["id"] >= 1
    assert room["name"] == "Orchid"
    assert room["capacity"] == 8
    assert db.list_rooms() == [room]


def test_list_rooms_orders_by_name_ignoring_capitals(store):
    for name in ["delta", "Bravo", "alpha", "Charlie"]:
        db.create_room(name, 2)
    assert [room["name"] for room in db.list_rooms()] == ["alpha", "Bravo", "Charlie", "delta"]


def test_database_itself_rejects_a_name_that_differs_only_by_capitals(store):
    db.create_room("Orchid", 8)
    with pytest.raises(db.DuplicateRoomName):
        db.create_room("orchid", 4)
    conn = sqlite3.connect(store)
    try:
        # Straight into the database, bypassing the Store: the index must refuse it.
        with pytest.raises(sqlite3.IntegrityError):
            conn.execute("INSERT INTO room (name, capacity) VALUES (?, ?)", ("ORCHID", 3))
    finally:
        conn.close()
    assert len(db.list_rooms()) == 1
    assert db.room_name_taken("oRCHID") is True
    assert db.room_name_taken("Lily") is False


def test_quotes_and_sql_words_are_saved_and_read_back_unchanged(store):
    nasty = "O'Brien \"; DROP TABLE room; --"
    db.create_room(nasty, 5)
    assert [room["name"] for room in db.list_rooms()] == [nasty]
