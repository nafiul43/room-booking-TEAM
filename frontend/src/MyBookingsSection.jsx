import { useCallback, useEffect, useState } from "react";
import { apiRequest, NETWORK_ERROR } from "./api.js";
import ConfirmDialog from "./ConfirmDialog.jsx";
import { formatDay } from "./bookingTimes.js";
import ErrorMessage from "./ErrorMessage.jsx";

const UNREACHABLE = "API not reachable";

function detailOf(failure) {
  return failure.message === NETWORK_ERROR ? UNREACHABLE : failure.message;
}

// The My bookings section: one state at a time (BR4.9) and a confirmation before Cancel (BR4.10).
// `name` is the entered name; the list is read again when it changes or reloadKey changes.
export default function MyBookingsSection({ name, reloadKey = 0, onCancelled }) {
  const who = (name || "").trim();
  const [state, setState] = useState({ status: "loading", bookings: [], detail: "" });
  const [pending, setPending] = useState(null); // { booking, opener }
  const [refusal, setRefusal] = useState("");

  const load = useCallback(async () => {
    try {
      const bookings = await apiRequest("/api/v1/bookings");
      setState({ status: bookings.length ? "list" : "empty", bookings, detail: "" });
    } catch (failure) {
      setState({ status: "error", bookings: [], detail: detailOf(failure) });
    }
  }, []);

  useEffect(() => {
    setRefusal("");
    if (!who) return undefined;
    let current = true;
    setState({ status: "loading", bookings: [], detail: "" });
    apiRequest("/api/v1/bookings")
      .then((bookings) => {
        if (current) setState({ status: bookings.length ? "list" : "empty", bookings, detail: "" });
      })
      .catch((failure) => {
        if (current) setState({ status: "error", bookings: [], detail: detailOf(failure) });
      });
    return () => {
      current = false;
    };
  }, [who, reloadKey]);

  async function confirmCancel() {
    const { booking } = pending;
    setPending(null);
    setRefusal("");
    try {
      await apiRequest(`/api/v1/bookings/${booking.id}`, { method: "DELETE" });
    } catch (failure) {
      setRefusal(detailOf(failure));
      return;
    }
    await load();
    if (onCancelled) onCancelled();
  }

  function dayAndTimes(booking) {
    return {
      day: formatDay(booking.start.slice(0, 10)),
      from: booking.start.slice(11, 16),
      to: booking.end.slice(11, 16),
    };
  }

  let body;
  if (!who) {
    body = <p className="hint">Enter your name to see your bookings.</p>;
  } else if (state.status === "loading") {
    body = <p>Loading your bookings...</p>;
  } else if (state.status === "error") {
    body = <ErrorMessage detail={state.detail} />;
  } else if (state.status === "empty") {
    body = <p>You have no upcoming bookings.</p>;
  } else {
    body = (
      <table>
        <thead>
          <tr>
            <th scope="col">Room</th>
            <th scope="col">Day</th>
            <th scope="col">Start</th>
            <th scope="col">End</th>
            <th scope="col">
              <span className="visually-hidden">Actions</span>
            </th>
          </tr>
        </thead>
        <tbody>
          {state.bookings.map((booking) => {
            const { day, from, to } = dayAndTimes(booking);
            return (
              <tr key={booking.id} data-testid="booking-row">
                <td>{booking.room_name}</td>
                <td>{day}</td>
                <td>{from}</td>
                <td>{to}</td>
                <td>
                  <button
                    type="button"
                    onClick={(event) => setPending({ booking, opener: event.currentTarget })}
                  >
                    Cancel
                  </button>
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    );
  }

  let dialog = null;
  if (pending) {
    const { day, from, to } = dayAndTimes(pending.booking);
    dialog = (
      <ConfirmDialog
        text={`Cancel your booking of ${pending.booking.room_name} on ${day}, ${from} to ${to}?`}
        confirmLabel="Cancel booking"
        opener={pending.opener}
        onConfirm={confirmCancel}
        onKeep={() => setPending(null)}
      />
    );
  }

  return (
    <div className="my-bookings" data-testid="section-my-bookings-body" aria-live="polite">
      {body}
      {who && <ErrorMessage detail={refusal} />}
      {dialog}
    </div>
  );
}
