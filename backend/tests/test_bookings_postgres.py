"""The no-overlap rule on PostgreSQL: the same unique pair, refused by the database itself.

Skipped unless the optional `psycopg` extra is importable and TEST_POSTGRES_URL points at a
PostgreSQL. It does not run in this project's checks yet (no PostgreSQL service in CI).
"""

import os

import pytest

psycopg = pytest.importorskip("psycopg", reason="the psycopg extra is not installed")

POSTGRES_URL = os.environ.get("TEST_POSTGRES_URL")

pytestmark = pytest.mark.skipif(not POSTGRES_URL, reason="TEST_POSTGRES_URL is not set")


def test_postgres_refuses_two_slot_rows_for_one_room_and_half_hour():
    with psycopg.connect(POSTGRES_URL, autocommit=True) as conn:
        conn.execute("DROP TABLE IF EXISTS booking_slot, booking, room CASCADE")
        conn.execute(
            "CREATE TABLE room (id SERIAL PRIMARY KEY, name TEXT NOT NULL, "
            "capacity INTEGER NOT NULL)"
        )
        conn.execute(
            "CREATE TABLE booking (id SERIAL PRIMARY KEY, "
            "room_id INTEGER NOT NULL REFERENCES room (id), "
            'user_name TEXT NOT NULL, start TEXT NOT NULL, "end" TEXT NOT NULL)'
        )
        conn.execute(
            "CREATE TABLE booking_slot (room_id INTEGER NOT NULL REFERENCES room (id), "
            "slot_start TEXT NOT NULL, "
            "booking_id INTEGER NOT NULL REFERENCES booking (id) ON DELETE CASCADE, "
            "UNIQUE (room_id, slot_start))"
        )
        try:
            room_id = conn.execute(
                "INSERT INTO room (name, capacity) VALUES ('Orchid', 8) RETURNING id"
            ).fetchone()[0]
            ids = [
                conn.execute(
                    'INSERT INTO booking (room_id, user_name, start, "end") '
                    "VALUES (%s, %s, %s, %s) RETURNING id",
                    (room_id, name, "2099-01-05T10:00", "2099-01-05T10:30"),
                ).fetchone()[0]
                for name in ("Ann", "Bob")
            ]
            slot = "INSERT INTO booking_slot (room_id, slot_start, booking_id) VALUES (%s, %s, %s)"
            conn.execute(slot, (room_id, "2099-01-05T10:00", ids[0]))
            with pytest.raises(psycopg.errors.UniqueViolation):
                conn.execute(slot, (room_id, "2099-01-05T10:00", ids[1]))
        finally:
            conn.execute("DROP TABLE IF EXISTS booking_slot, booking, room CASCADE")
