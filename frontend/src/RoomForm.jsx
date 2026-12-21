import { useRef, useState } from "react";
import { apiRequest } from "./api.js";
import ErrorMessage from "./ErrorMessage.jsx";

// Adds a room. A refusal keeps what was typed and shows the detail (BR2.8).
export default function RoomForm({ onAdded }) {
  const [name, setName] = useState("");
  const [capacity, setCapacity] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [status, setStatus] = useState("");
  const nameRef = useRef(null);
  const capacityRef = useRef(null);

  async function submit(event) {
    event.preventDefault();
    setBusy(true);
    setError("");
    setStatus("");
    try {
      const room = await apiRequest("/api/v1/rooms", {
        method: "POST",
        body: { name, capacity: capacity === "" ? null : Number(capacity) },
      });
      setName("");
      setCapacity("");
      setStatus(`Added ${room.name}.`);
      onAdded(room);
    } catch (failure) {
      setError(failure.message);
      const target = failure.message.startsWith("Capacity") ? capacityRef : nameRef;
      if (target.current) target.current.focus();
    } finally {
      setBusy(false);
    }
  }

  return (
    <form className="room-form" onSubmit={submit} noValidate data-testid="room-form">
      <div className="form-row">
        <label htmlFor="room-name-input">Room name</label>
        <input
          id="room-name-input"
          ref={nameRef}
          type="text"
          value={name}
          data-testid="room-name"
          onChange={(event) => setName(event.target.value)}
        />
      </div>
      <div className="form-row">
        <label htmlFor="room-capacity-input">Capacity</label>
        <input
          id="room-capacity-input"
          ref={capacityRef}
          type="number"
          value={capacity}
          data-testid="room-capacity"
          onChange={(event) => setCapacity(event.target.value)}
        />
      </div>
      <button type="submit" disabled={busy} data-testid="room-add">
        {busy ? "Adding..." : "Add room"}
      </button>
      <ErrorMessage detail={error} />
      <p className="status" role="status" aria-live="polite" data-testid="room-status">
        {status}
      </p>
    </form>
  );
}
