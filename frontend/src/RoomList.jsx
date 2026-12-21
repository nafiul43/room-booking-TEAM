import { useState } from "react";
import ConfirmDialog from "./ConfirmDialog.jsx";
import ErrorMessage from "./ErrorMessage.jsx";

// The sentence the Remove dialog shows (BR4.10): the count is read from the room list.
function removeText(room) {
  const count = room.upcoming_bookings || 0;
  const cancelling =
    count === 0
      ? ""
      : ` ${count} upcoming ${count === 1 ? "booking" : "bookings"} will be cancelled.`;
  return `Remove ${room.name}?${cancelling} Past bookings are kept as history.`;
}

// The room list in one state at a time: loading, empty, error or populated (BR2.5).
// onRemove(room) returns a promise; a rejection's message is shown with the list.
export default function RoomList({ status, rooms, detail, onRetry, onRemove }) {
  const [pending, setPending] = useState(null); // { room, opener }
  const [refusal, setRefusal] = useState("");

  async function confirmRemove() {
    const { room } = pending;
    setPending(null);
    setRefusal("");
    if (!onRemove) return;
    try {
      await onRemove(room);
    } catch (failure) {
      setRefusal(failure.message);
    }
  }

  return (
    <div className="room-list" data-testid="room-list" aria-live="polite">
      {status === "loading" && <p data-testid="rooms-loading">Loading rooms...</p>}
      {status === "empty" && (
        <p data-testid="rooms-empty">No rooms yet. Add the first room below.</p>
      )}
      {status === "error" && (
        <>
          <ErrorMessage detail={`Could not load rooms: ${detail}`} />
          <button type="button" onClick={onRetry}>
            Try again
          </button>
        </>
      )}
      {status === "populated" && (
        <table>
          <thead>
            <tr>
              <th scope="col">Name</th>
              <th scope="col">Capacity</th>
              <th scope="col">
                <span className="visually-hidden">Actions</span>
              </th>
            </tr>
          </thead>
          <tbody>
            {rooms.map((room) => (
              <tr key={room.id} data-testid="room-row">
                <td>{room.name}</td>
                <td>{room.capacity}</td>
                <td>
                  <button
                    type="button"
                    aria-label={`Remove ${room.name}`}
                    onClick={(event) => setPending({ room, opener: event.currentTarget })}
                  >
                    Remove
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
      <ErrorMessage detail={refusal} />
      {pending && (
        <ConfirmDialog
          text={removeText(pending.room)}
          confirmLabel="Remove room"
          opener={pending.opener}
          onConfirm={confirmRemove}
          onKeep={() => setPending(null)}
        />
      )}
    </div>
  );
}
