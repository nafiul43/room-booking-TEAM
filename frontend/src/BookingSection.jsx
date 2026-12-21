import { useEffect, useState } from "react";
import { apiRequest } from "./api.js";
import BookingForm from "./BookingForm.jsx";
import ErrorMessage from "./ErrorMessage.jsx";

// The Book a room section: loads the rooms the form offers. reloadKey changes when a room is
// added, so the choice list follows the Rooms section.
export default function BookingSection({ requireName, reloadKey = 0, onBooked }) {
  const [state, setState] = useState({ status: "loading", rooms: [], detail: "" });

  useEffect(() => {
    let current = true;
    apiRequest("/api/v1/rooms")
      .then((rooms) => current && setState({ status: "ready", rooms, detail: "" }))
      .catch(
        (failure) => current && setState({ status: "error", rooms: [], detail: failure.message }),
      );
    return () => {
      current = false;
    };
  }, [reloadKey]);

  if (state.status === "loading") return <p>Loading rooms...</p>;
  if (state.status === "error") {
    return <ErrorMessage detail={`Could not load rooms: ${state.detail}`} />;
  }
  return <BookingForm rooms={state.rooms} requireName={requireName} onBooked={onBooked} />;
}
