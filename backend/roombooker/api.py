"""The Room Booker API. Every route starts with /api.

Every error is the JSON {"detail": "<message>"} (BR1.5).
"""

import logging
import re
from contextlib import asynccontextmanager
from datetime import datetime, time
from urllib.parse import unquote

from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, Response
from starlette.exceptions import HTTPException as StarletteHTTPException

from roombooker import db

logger = logging.getLogger("roombooker")

GENERIC_ERROR = "Something went wrong on the server. Please try again."


def _error(status_code: int, message: str) -> JSONResponse:
    return JSONResponse(status_code=status_code, content={"detail": message})


def _validation_message(exc: RequestValidationError) -> str:
    """Turn the framework's list of problems into one readable sentence."""
    first = exc.errors()[0] if exc.errors() else {}
    where = [str(part) for part in first.get("loc", ()) if part not in ("body", "query", "path")]
    field = ".".join(where)
    problem = str(first.get("msg", "is not valid")).rstrip(".")
    if field:
        return f"The request is not valid: {field}: {problem}."
    return f"The request is not valid: {problem}."


MAX_CAPACITY = 2147483647
NAME_REQUIRED = "Room name is required."
CAPACITY_INVALID = f"Capacity must be a whole number from 1 to {MAX_CAPACITY}."


def read_user(value: str | None) -> str | None:
    """The one place that reads X-User: percent-decoded, a malformed value means no name."""
    if not value:
        return None
    try:
        decoded = unquote(value, errors="strict")
    except UnicodeDecodeError:
        return None
    return decoded.strip() or None


def current_user(x_user: str | None = Header(default=None)) -> str | None:
    return read_user(x_user)


def check_room(body: object) -> tuple[str, int]:
    """Return the trimmed name and capacity, or raise a 400 naming the field (BR2.1, BR2.2)."""
    data = body if isinstance(body, dict) else {}
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        raise HTTPException(status_code=400, detail=NAME_REQUIRED)
    capacity = data.get("capacity")
    if isinstance(capacity, bool) or not isinstance(capacity, int):
        raise HTTPException(status_code=400, detail=CAPACITY_INVALID)
    if not 1 <= capacity <= MAX_CAPACITY:
        raise HTTPException(status_code=400, detail=CAPACITY_INVALID)
    return name.strip(), capacity


NAME_FIRST = "Enter your name first."
CHOOSE_ROOM = "Choose a room."
ROOM_NOT_FOUND = "Room not found."
TIMES_INVALID = "Start and end must be local times like 2026-12-21T10:00."
SAME_DAY = "A booking must start and end on the same day."
OPEN_HOURS = "Rooms can be booked Monday to Friday, 08:00 to 18:00."
HALF_HOURS = "Times must be on the hour or half hour."
END_AFTER_START = "The end must be after the start."
START_IN_PAST = "The start is in the past."
BUSY = "The system is busy. Please try again."
TIME_FORMAT = "%Y-%m-%dT%H:%M"
TIME_TEXT = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:00)?")
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
OPENS = time(8, 0)
CLOSES = time(18, 0)


def parse_local_time(value: object) -> datetime:
    """The one parser for booking times: YYYY-MM-DDTHH:MM or ...:00, no time zone (BR3.3)."""
    if not isinstance(value, str) or not TIME_TEXT.fullmatch(value):
        raise HTTPException(status_code=400, detail=TIMES_INVALID)
    try:
        return datetime.strptime(value[:16], TIME_FORMAT)
    except ValueError:
        raise HTTPException(status_code=400, detail=TIMES_INVALID) from None


def check_booking(user: str | None, body: object) -> tuple[dict, str, str]:
    """Run BR3.1 to BR3.7 in order; return the room, start and end text, or raise the refusal."""
    if user is None:
        raise HTTPException(status_code=400, detail=NAME_FIRST)
    data = body if isinstance(body, dict) else {}
    room_id = data.get("room_id")
    if isinstance(room_id, bool) or not isinstance(room_id, int):
        raise HTTPException(status_code=400, detail=CHOOSE_ROOM)
    room = db.get_room(room_id) if -(2**63) <= room_id < 2**63 else None
    if room is None:
        raise HTTPException(status_code=404, detail=ROOM_NOT_FOUND)
    start = parse_local_time(data.get("start"))
    end = parse_local_time(data.get("end"))
    if start.date() != end.date():
        raise HTTPException(status_code=400, detail=SAME_DAY)
    if start.weekday() >= 5 or start.time() < OPENS or end.time() > CLOSES:
        raise HTTPException(status_code=400, detail=OPEN_HOURS)
    if start.minute not in (0, 30) or end.minute not in (0, 30):
        raise HTTPException(status_code=400, detail=HALF_HOURS)
    if end <= start:
        raise HTTPException(status_code=400, detail=END_AFTER_START)
    if start < datetime.now().replace(second=0, microsecond=0):
        raise HTTPException(status_code=400, detail=START_IN_PAST)
    return room, start.strftime(TIME_FORMAT), end.strftime(TIME_FORMAT)


BOOKING_NOT_FOUND = "Booking not found."
NOT_YOURS = "You can only cancel your own bookings."
ALREADY_ENDED = "That booking has already ended."
LARGEST_ID = 2**63 - 1


def whole_number(text: str) -> int | None:
    """A route id as a whole number the database can hold, or None (NFR2.14)."""
    if not (text.isascii() and text.isdigit()):
        return None
    value = int(text)
    return value if value <= LARGEST_ID else None


def now_text() -> str:
    return datetime.now().strftime(TIME_FORMAT)


def _day(moment: datetime) -> str:
    return f"{WEEKDAYS[moment.weekday()]} {moment.day} {MONTHS[moment.month - 1]}"


def clash_message(room_name: str, clash_start: str | None, clash_end: str | None) -> str:
    """The 409 sentence: the taken time, never the name of who holds it (BR3.9)."""
    if clash_start is None or clash_end is None:
        return f"{room_name} was just booked at that time. Please try again."
    first = datetime.strptime(clash_start, TIME_FORMAT)
    last = datetime.strptime(clash_end, TIME_FORMAT)
    return (
        f"{room_name} is already booked from {first:%H:%M} to {last:%H:%M} on {_day(first)}."
    )


async def read_body(request: Request) -> object:
    """The body as plain JSON, or None when it is not JSON, so refusals are 400 not 422."""
    try:
        return await request.json()
    except ValueError:
        return None


def _duplicate(name: str) -> HTTPException:
    return HTTPException(status_code=409, detail=f'A room named "{name}" already exists.')


@asynccontextmanager
async def _lifespan(app: FastAPI):
    db.start_store()  # creates the room and booking tables and indexes only when missing
    yield


def create_app() -> FastAPI:
    app = FastAPI(lifespan=_lifespan)

    @app.exception_handler(StarletteHTTPException)
    async def http_error(request: Request, exc: StarletteHTTPException) -> JSONResponse:
        # A route's own refusal, an unknown path or a wrong method.
        return _error(exc.status_code, str(exc.detail))

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError) -> JSONResponse:
        return _error(422, _validation_message(exc))

    @app.exception_handler(Exception)
    async def unexpected_error(request: Request, exc: Exception) -> JSONResponse:
        # The real error goes to the server log only; the page gets a fixed sentence.
        logger.error("Unexpected error on %s", request.url.path, exc_info=exc)
        return _error(500, GENERIC_ERROR)

    @app.get("/api/health")
    def health() -> dict:
        """Answer 200 {"status": "ok"}. Reads no header and no database (BR1.1)."""
        return {"status": "ok"}

    @app.post("/api/v1/rooms", status_code=201)
    async def add_room(request: Request, user: str | None = Depends(current_user)) -> dict:
        """Create a room. The body is read as plain JSON so refusals are 400, never 422."""
        try:
            body = await request.json()
        except ValueError:
            body = None
        name, capacity = check_room(body)
        if db.room_name_taken(name):
            raise _duplicate(name)
        try:
            return {**db.create_room(name, capacity), "upcoming_bookings": 0}
        except db.DuplicateRoomName:
            raise _duplicate(name) from None

    @app.get("/api/v1/rooms")
    def rooms(user: str | None = Depends(current_user)) -> list[dict]:
        """Every room in use in name order, each with its count of upcoming bookings."""
        return db.list_rooms(counts=True)

    @app.delete("/api/v1/rooms/{room_id}", status_code=204)
    def remove_room(room_id: str) -> Response:
        """Remove a room: cancel its bookings not yet ended, keep the rest as history (BR4.6)."""
        whole = whole_number(room_id)
        if whole is None:
            raise HTTPException(status_code=404, detail=ROOM_NOT_FOUND)
        try:
            cancelled = db.remove_room(whole)
        except db.RoomNotFound:
            raise HTTPException(status_code=404, detail=ROOM_NOT_FOUND) from None
        except db.StoreBusy:
            logger.warning("Room removal busy for room %s: the write turn was not free", whole)
            raise HTTPException(status_code=503, detail=BUSY) from None
        logger.info("Removed room %s at %s, %s bookings cancelled", whole, now_text(), cancelled)
        return Response(status_code=204)

    @app.get("/api/v1/bookings")
    def my_bookings(user: str | None = Depends(current_user)) -> list[dict]:
        """The caller's bookings that have not ended, soonest first (BR4.2)."""
        if user is None:
            raise HTTPException(status_code=400, detail=NAME_FIRST)
        return db.list_bookings_for(user)

    @app.delete("/api/v1/bookings/{booking_id}", status_code=204)
    def cancel_booking(booking_id: str, user: str | None = Depends(current_user)) -> Response:
        """Cancel one of your bookings: name, exists, owner, not ended, in that order (BR4.4)."""
        if user is None:
            raise HTTPException(status_code=400, detail=NAME_FIRST)
        whole = whole_number(booking_id)
        if whole is None:
            raise HTTPException(status_code=404, detail=BOOKING_NOT_FOUND)
        try:
            booking = db.cancel_booking(whole, user)
        except db.BookingNotFound:
            raise HTTPException(status_code=404, detail=BOOKING_NOT_FOUND) from None
        except db.NotYourBooking:
            raise HTTPException(status_code=403, detail=NOT_YOURS) from None
        except db.BookingEnded:
            raise HTTPException(status_code=404, detail=ALREADY_ENDED) from None
        except db.StoreBusy:
            logger.warning("Cancel busy for booking %s: the write turn was not free", whole)
            raise HTTPException(status_code=503, detail=BUSY) from None
        logger.info(
            "Cancelled booking %s at %s (room %s, %s to %s)",
            booking["id"], now_text(), booking["room_id"], booking["start"], booking["end"],
        )
        return Response(status_code=204)

    @app.post("/api/v1/bookings", status_code=201)
    def add_booking(
        body: object = Depends(read_body), user: str | None = Depends(current_user)
    ) -> dict:
        """Book a room. A plain def, so a wait for the write turn never blocks the server."""
        room, start, end = check_booking(user, body)
        try:
            booking = db.create_booking(room["id"], user, start, end)
        except db.BookingOverlap as clash:
            message = clash_message(room["name"], clash.clash_start, clash.clash_end)
            raise HTTPException(status_code=409, detail=message) from None
        except db.RoomNotFound:  # removed between the look-first and the write turn (NFR1.10)
            raise HTTPException(status_code=404, detail=ROOM_NOT_FOUND) from None
        except db.StoreBusy:
            logger.warning("Booking busy for room %s: the write turn was not free", room["id"])
            raise HTTPException(status_code=503, detail=BUSY) from None
        return {**booking, "room_name": room["name"]}

    return app


app = create_app()
