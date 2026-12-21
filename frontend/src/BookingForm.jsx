import { useEffect, useState } from "react";
import { apiRequest } from "./api.js";
import { endTimes, formatDay, isWeekend, startTimes, todayText } from "./bookingTimes.js";
import ErrorMessage from "./ErrorMessage.jsx";

// Books a room. Offers only valid choices, keeps the picks after a refusal and says
// what happened (BR3.11). requireName() is the name-first check of BR2.7.
export default function BookingForm({ rooms, requireName, onBooked }) {
  const [roomId, setRoomId] = useState(rooms.length ? String(rooms[0].id) : "");
  const [date, setDate] = useState(todayText());
  const [start, setStart] = useState("09:00");
  const [end, setEnd] = useState("10:00");
  const [phase, setPhase] = useState({ kind: "default", message: "" });

  // The rooms arrive after the first render; pick the first one then.
  useEffect(() => {
    if (rooms.length && !rooms.some((room) => String(room.id) === roomId)) {
      setRoomId(String(rooms[0].id));
    }
  }, [rooms, roomId]);

  const noRooms = rooms.length === 0;
  const weekend = isWeekend(date);
  const submitting = phase.kind === "submitting";

  function changed(setter) {
    return (event) => {
      setter(event.target.value);
      setPhase({ kind: "default", message: "" });
    };
  }

  function changeStart(event) {
    const next = event.target.value;
    setStart(next);
    if (!endTimes(next).includes(end)) setEnd(endTimes(next)[0]);
    setPhase({ kind: "default", message: "" });
  }

  async function submit(event) {
    event.preventDefault();
    if (!requireName()) return;
    setPhase({ kind: "submitting", message: "" });
    try {
      const booking = await apiRequest("/api/v1/bookings", {
        method: "POST",
        body: { room_id: Number(roomId), start: `${date}T${start}`, end: `${date}T${end}` },
      });
      const day = formatDay(booking.start.slice(0, 10));
      const from = booking.start.slice(11, 16);
      const to = booking.end.slice(11, 16);
      setPhase({
        kind: "success",
        message: `Booked ${booking.room_name}, ${day} ${from} to ${to}.`,
      });
      if (onBooked) onBooked();
    } catch (failure) {
      setPhase({ kind: failure.status === 409 ? "conflict" : "rejected", message: failure.message });
    }
  }

  return (
    <form className="booking-form" onSubmit={submit} noValidate data-testid="booking-form">
      <div className="form-row">
        <label htmlFor="booking-room">Room</label>
        <select id="booking-room" value={roomId} disabled={noRooms} onChange={changed(setRoomId)}>
          {rooms.map((room) => (
            <option key={room.id} value={room.id}>
              {room.name}
            </option>
          ))}
        </select>
      </div>
      <div className="form-row">
        <label htmlFor="booking-date">Date</label>
        <input
          id="booking-date"
          type="date"
          min={todayText()}
          value={date}
          disabled={noRooms}
          onChange={changed(setDate)}
        />
      </div>
      <div className="form-row">
        <label htmlFor="booking-start">Start</label>
        <select id="booking-start" value={start} disabled={noRooms} onChange={changeStart}>
          {startTimes().map((time) => (
            <option key={time} value={time}>
              {time}
            </option>
          ))}
        </select>
      </div>
      <div className="form-row">
        <label htmlFor="booking-end">End</label>
        <select id="booking-end" value={end} disabled={noRooms} onChange={changed(setEnd)}>
          {endTimes(start).map((time) => (
            <option key={time} value={time}>
              {time}
            </option>
          ))}
        </select>
      </div>
      <button type="submit" disabled={noRooms || weekend || submitting}>
        {submitting ? "Booking..." : "Book"}
      </button>
      {noRooms && <p className="hint booking-note">Add a room first.</p>}
      {weekend && (
        <p className="hint booking-note" data-testid="booking-weekend">
          Rooms can be booked Monday to Friday.
        </p>
      )}
      {phase.kind === "conflict" && (
        <div className="booking-conflict" data-testid="booking-conflict">
          <ErrorMessage detail={phase.message} />
        </div>
      )}
      {phase.kind === "rejected" && <ErrorMessage detail={phase.message} />}
      <p className="status" role="status" aria-live="polite" data-testid="booking-status">
        {phase.kind === "success" ? phase.message : ""}
      </p>
    </form>
  );
}
