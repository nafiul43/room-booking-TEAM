"""The Store: the only module that talks to the database.

The connection is chosen by the DATABASE_URL environment variable. With no
value, a SQLite file named roombooker.db in the current folder is used.
PostgreSQL support arrives with U3, where the no-overlap rule first needs it.
"""

import os
import sqlite3
import string
from contextlib import contextmanager
from datetime import datetime, timedelta

DEFAULT_DATABASE_URL = "sqlite:///roombooker.db"
SQLITE_PREFIX = "sqlite:///"
DEFAULT_BOOKING_BUSY_SECONDS = 5.0
SLOT_FORMAT = "%Y-%m-%dT%H:%M"
SLOT_LENGTH = timedelta(minutes=30)
LOCKED_MESSAGE = "database is locked"
SLOT_PAIR_MESSAGE = "booking_slot.room_id, booking_slot.slot_start"


def database_url() -> str:
    """Return the configured database URL, or the SQLite default."""
    return os.environ.get("DATABASE_URL") or DEFAULT_DATABASE_URL


def booking_busy_seconds() -> float:
    """How long a booking waits for its turn to write (BOOKING_BUSY_SECONDS, default 5)."""
    try:
        return float(os.environ.get("BOOKING_BUSY_SECONDS", ""))
    except ValueError:
        return DEFAULT_BOOKING_BUSY_SECONDS


def _sqlite_path() -> str:
    url = database_url()
    if not url.startswith(SQLITE_PREFIX):
        scheme = url.split(":", 1)[0]
        raise ValueError(f"Unsupported database scheme '{scheme}'. Only sqlite is supported yet.")
    return url[len(SQLITE_PREFIX):]


def connect(**options) -> sqlite3.Connection:
    """Open a connection for the configured database URL, foreign keys switched on."""
    conn = sqlite3.connect(_sqlite_path(), **options)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


class DuplicateRoomName(Exception):
    """The database refused a room whose name matches an existing one (BR2.3)."""


class BookingOverlap(Exception):
    """The database refused a booking because a half-hour of the room is already held (BR3.8).

    clash_start and clash_end are the times of the earliest clashing booking, or None when
    that booking vanished before it could be read. Never the name of its owner (NFR2.10).
    """

    def __init__(self, clash_start: str | None, clash_end: str | None):
        super().__init__("overlap")
        self.clash_start = clash_start
        self.clash_end = clash_end


class StoreBusy(Exception):
    """Another booking held the write turn for longer than BOOKING_BUSY_SECONDS (NFR1.5)."""


class RoomNotFound(Exception):
    """No room has this id, or it is already removed (BR4.6, BR4.7)."""


class BookingNotFound(Exception):
    """No booking has this id (BR4.4)."""


class NotYourBooking(Exception):
    """The booking belongs to someone else (BR4.4)."""


class BookingEnded(Exception):
    """The booking has already ended, so it can no longer be cancelled (BR4.4)."""


def _fold(column: str) -> str:
    """SQL that folds the letters A to Z to lower case and nothing else.

    One expression is used by the unique index, the look-first check and the list
    order, so all three agree on every engine (BR2.3). SQLite has no translate(),
    so it is a chain of replace() calls built from the 26 letters.
    """
    expression = column
    for upper, lower in zip(string.ascii_uppercase, string.ascii_lowercase, strict=True):
        expression = f"replace({expression}, '{upper}', '{lower}')"
    return expression


FOLDED_NAME = _fold("name")


def init_db() -> None:
    """Create the room table and its unique index when missing. Safe to repeat."""
    conn = connect()
    try:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS room ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "name TEXT NOT NULL, "
            "capacity INTEGER NOT NULL)"
        )
        conn.execute(f"CREATE UNIQUE INDEX IF NOT EXISTS room_name_folded ON room ({FOLDED_NAME})")
        conn.commit()
    finally:
        conn.close()


def init_booking_tables() -> None:
    """Create the booking and booking_slot tables when missing. Safe to repeat (NFR6.6).

    WAL mode lets list reads run while a booking holds the write turn. The unique pair
    (room_id, slot_start) is what makes the database refuse an overlap (BR3.8).
    """
    conn = connect()
    try:
        conn.execute("PRAGMA journal_mode = WAL")
        conn.execute(
            "CREATE TABLE IF NOT EXISTS booking ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "room_id INTEGER NOT NULL REFERENCES room (id), "
            "user_name TEXT NOT NULL, "
            "start TEXT NOT NULL, "
            '"end" TEXT NOT NULL)'
        )
        conn.execute(
            "CREATE TABLE IF NOT EXISTS booking_slot ("
            "room_id INTEGER NOT NULL REFERENCES room (id), "
            "slot_start TEXT NOT NULL, "
            "booking_id INTEGER NOT NULL REFERENCES booking (id) ON DELETE CASCADE, "
            "UNIQUE (room_id, slot_start))"
        )
        conn.commit()
    finally:
        conn.close()


@contextmanager
def _write_turn():
    """Take the one write turn, wait up to BOOKING_BUSY_SECONDS, and commit on a clean exit.

    Any error rolls the whole turn back. Raises StoreBusy when the turn is not free in time.
    """
    conn = connect(timeout=booking_busy_seconds(), isolation_level=None)
    try:
        try:
            conn.execute("BEGIN IMMEDIATE")  # take the write turn first
        except sqlite3.OperationalError as exc:
            if LOCKED_MESSAGE in str(exc):
                raise StoreBusy() from exc
            raise
        try:
            yield conn
            conn.execute("COMMIT")
        except BaseException:
            if conn.in_transaction:
                conn.execute("ROLLBACK")
            raise
    finally:
        conn.close()


def upgrade_room_table() -> None:
    """Bring a room table made by an earlier version up to date in one write turn (BR4.11).

    Adds removed_at when missing and swaps the name index for one that covers only rooms not
    removed. The old index is told from the new by its stored SQL mentioning removed_at, so a
    second run changes nothing. A busy write turn raises StoreBusy and keeps the old index.
    """
    with _write_turn() as conn:
        columns = [row[1] for row in conn.execute("PRAGMA table_info(room)")]
        if "removed_at" not in columns:
            conn.execute("ALTER TABLE room ADD COLUMN removed_at TEXT")
        row = conn.execute(
            "SELECT sql FROM sqlite_master WHERE type = 'index' AND name = 'room_name_folded'"
        ).fetchone()
        if row is None or "removed_at" not in (row[0] or ""):
            conn.execute("DROP INDEX IF EXISTS room_name_folded")
            conn.execute(
                f"CREATE UNIQUE INDEX room_name_folded ON room ({FOLDED_NAME}) "
                "WHERE removed_at IS NULL"
            )


def start_store() -> None:
    """Everything the API needs at start-up: the tables, then the room upgrade (BR4.11)."""
    init_db()
    init_booking_tables()
    upgrade_room_table()


def create_room(name: str, capacity: int) -> dict:
    """Save a room with its name trimmed; raise DuplicateRoomName if the name is taken."""
    name = name.strip()
    conn = connect()
    try:
        try:
            cursor = conn.execute(
                "INSERT INTO room (name, capacity) VALUES (?, ?)", (name, capacity)
            )
            conn.commit()
        except sqlite3.IntegrityError as exc:
            raise DuplicateRoomName(name) from exc
        return {"id": cursor.lastrowid, "name": name, "capacity": capacity}
    finally:
        conn.close()


def _now() -> str:
    """The current office time to the minute, as YYYY-MM-DDTHH:MM (server local time)."""
    return datetime.now().strftime(SLOT_FORMAT)


def _in_use(conn: sqlite3.Connection) -> str:
    """SQL condition for a room not removed (BR4.7).

    A room table not yet upgraded has no removed_at column and so no removed rooms; only the
    early room-only tests ever see that shape, because start_store() always upgrades.
    """
    columns = [row[1] for row in conn.execute("PRAGMA table_info(room)")]
    return "removed_at IS NULL" if "removed_at" in columns else "1 = 1"


def room_name_taken(name: str) -> bool:
    """True when a room in use has a matching name, ignoring A-Z capitals and edge spaces."""
    conn = connect()
    try:
        row = conn.execute(
            f"SELECT 1 FROM room WHERE {_in_use(conn)} AND {FOLDED_NAME} = {_fold('?')}",
            (name.strip(),),
        ).fetchone()
        return row is not None
    finally:
        conn.close()


def list_rooms(counts: bool = False) -> list[dict]:
    """Every room not removed, ordered by the folded name.

    With counts, each room also carries upcoming_bookings: the bookings of all people whose
    end is later than now, exactly the ones removing the room would cancel (BR4.8).
    """
    conn = connect()
    try:
        upcoming = ', (SELECT COUNT(*) FROM booking b WHERE b.room_id = room.id AND b."end" > ?)'
        rows = conn.execute(
            f"SELECT id, name, capacity{upcoming if counts else ''} FROM room "
            f"WHERE {_in_use(conn)} ORDER BY {FOLDED_NAME}, id",
            (_now(),) if counts else (),
        ).fetchall()
        rooms = [{"id": r[0], "name": r[1], "capacity": r[2]} for r in rows]
        if counts:
            for room, row in zip(rooms, rows, strict=True):
                room["upcoming_bookings"] = row[3]
        return rooms
    finally:
        conn.close()


def get_room(room_id: int) -> dict | None:
    """The room with this id, or None when there is none or it is removed."""
    conn = connect()
    try:
        row = conn.execute(
            f"SELECT id, name, capacity FROM room WHERE id = ? AND {_in_use(conn)}", (room_id,)
        ).fetchone()
        return None if row is None else {"id": row[0], "name": row[1], "capacity": row[2]}
    finally:
        conn.close()


def _half_hours(start: str, end: str) -> list[str]:
    """Every half-hour from start up to, not including, end, in ascending order."""
    slots = []
    moment = datetime.strptime(start, SLOT_FORMAT)
    stop = datetime.strptime(end, SLOT_FORMAT)
    while moment < stop:
        slots.append(moment.strftime(SLOT_FORMAT))
        moment += SLOT_LENGTH
    return slots


def _clash(conn: sqlite3.Connection, room_id: int, slots: list[str]) -> tuple:
    """Start and end of the booking holding the earliest of these slots; never its owner."""
    marks = ", ".join("?" for _ in slots)
    row = conn.execute(
        'SELECT b.start, b."end" FROM booking_slot s JOIN booking b ON b.id = s.booking_id '
        f"WHERE s.room_id = ? AND s.slot_start IN ({marks}) ORDER BY s.slot_start LIMIT 1",
        (room_id, *slots),
    ).fetchone()
    return (None, None) if row is None else (row[0], row[1])


def create_booking(room_id: int, user_name: str, start: str, end: str) -> dict:
    """Save a booking and one slot row per half-hour in one transaction (BR3.8).

    Raises BookingOverlap when the database refuses a held half-hour, and StoreBusy when
    the write turn is not free within BOOKING_BUSY_SECONDS. Times are YYYY-MM-DDTHH:MM.
    """
    slots = _half_hours(start, end)
    try:
        with _write_turn() as conn:
            # The room is read again inside the write turn, so a removal that committed
            # first wins and a booking never lands on a removed room (BR4.7, NFR1.10).
            if conn.execute(
                f"SELECT 1 FROM room WHERE id = ? AND {_in_use(conn)}", (room_id,)
            ).fetchone() is None:
                raise RoomNotFound(room_id)
            cursor = conn.execute(
                'INSERT INTO booking (room_id, user_name, start, "end") VALUES (?, ?, ?, ?)',
                (room_id, user_name, start, end),
            )
            booking_id = cursor.lastrowid
            for slot in slots:  # ascending, so two bookings never wait in opposite orders
                conn.execute(
                    "INSERT INTO booking_slot (room_id, slot_start, booking_id) VALUES (?, ?, ?)",
                    (room_id, slot, booking_id),
                )
    except sqlite3.IntegrityError as exc:
        if SLOT_PAIR_MESSAGE not in str(exc):
            raise
        # The turn is rolled back; the clash is read outside any transaction.
        reader = connect()
        try:
            clash = _clash(reader, room_id, slots)
        finally:
            reader.close()
        raise BookingOverlap(*clash) from exc
    return {
        "id": booking_id,
        "room_id": room_id,
        "user_name": user_name,
        "start": start,
        "end": end,
    }


def list_bookings_for(user_name: str) -> list[dict]:
    """The bookings of this person that have not ended, soonest first (BR4.2, BR4.3).

    Names match ignoring A-Z capitals and edge spaces. Bookings of rooms since removed
    are all ended or deleted, so none of them is listed.
    """
    conn = connect()
    try:
        rows = conn.execute(
            'SELECT b.id, b.room_id, r.name, b.user_name, b.start, b."end" '
            "FROM booking b JOIN room r ON r.id = b.room_id "
            f'WHERE {_fold("b.user_name")} = {_fold("?")} AND b."end" > ? '
            "ORDER BY b.start, b.id",
            (user_name.strip(), _now()),
        ).fetchall()
        keys = ("id", "room_id", "room_name", "user_name", "start", "end")
        return [dict(zip(keys, row, strict=True)) for row in rows]
    finally:
        conn.close()


def cancel_booking(booking_id: int, user_name: str) -> dict:
    """Delete one of this person's bookings that has not ended; its slots go with it (BR4.5).

    Existence, owner and ended are checked inside the write turn, in that order (BR4.4).
    Raises BookingNotFound, NotYourBooking, BookingEnded or StoreBusy; nothing changes then.
    """
    with _write_turn() as conn:
        row = conn.execute(
            f'SELECT id, room_id, user_name, start, "end", {_fold("user_name")} = {_fold("?")} '
            "FROM booking WHERE id = ?",
            (user_name.strip(), booking_id),
        ).fetchone()
        if row is None:
            raise BookingNotFound(booking_id)
        if not row[5]:
            raise NotYourBooking(booking_id)
        if row[4] <= _now():
            raise BookingEnded(booking_id)
        if conn.execute("DELETE FROM booking WHERE id = ?", (booking_id,)).rowcount == 0:
            raise BookingNotFound(booking_id)
    return {"id": row[0], "room_id": row[1], "start": row[3], "end": row[4]}


def remove_room(room_id: int) -> int:
    """Remove a room in one step: delete its bookings that have not ended, mark it removed.

    Bookings that have ended stay as history (BR4.6). Returns how many were cancelled.
    Raises RoomNotFound for a missing or already removed room and StoreBusy when the write
    turn is not free; any failure half-way rolls the whole step back (NFR1.7).
    """
    now = _now()
    with _write_turn() as conn:
        if conn.execute(
            f"SELECT 1 FROM room WHERE id = ? AND {_in_use(conn)}", (room_id,)
        ).fetchone() is None:
            raise RoomNotFound(room_id)
        cancelled = conn.execute(
            'DELETE FROM booking WHERE room_id = ? AND "end" > ?', (room_id, now)
        ).rowcount
        conn.execute("UPDATE room SET removed_at = ? WHERE id = ?", (now, room_id))
    return cancelled
