import { useCallback, useEffect, useState } from "react";
import { apiRequest, NETWORK_ERROR } from "./api.js";
import RoomForm from "./RoomForm.jsx";
import RoomList from "./RoomList.jsx";

// The Rooms section: the list, the add form and Remove (US1.1 to US1.3). reloadKey changes when
// a booking is made or cancelled, so each room's upcoming count stays fresh.
export default function RoomsSection({ onRoomAdded, onRoomRemoved, reloadKey = 0 }) {
  const [state, setState] = useState({ status: "loading", rooms: [], detail: "" });

  const load = useCallback(async (showLoading) => {
    if (showLoading) setState({ status: "loading", rooms: [], detail: "" });
    try {
      const rooms = await apiRequest("/api/v1/rooms");
      setState({ status: rooms.length ? "populated" : "empty", rooms, detail: "" });
    } catch (failure) {
      setState({ status: "error", rooms: [], detail: failure.message });
    }
  }, []);

  useEffect(() => {
    load(false);
  }, [load, reloadKey]);

  async function removeRoom(room) {
    try {
      await apiRequest(`/api/v1/rooms/${room.id}`, { method: "DELETE" });
    } catch (failure) {
      throw failure.message === NETWORK_ERROR ? new Error("API not reachable") : failure;
    }
    await load(false);
    if (onRoomRemoved) onRoomRemoved();
  }

  return (
    <>
      <RoomList {...state} onRetry={() => load(true)} onRemove={removeRoom} />
      <RoomForm
        onAdded={() => {
          load(false);
          if (onRoomAdded) onRoomAdded();
        }}
      />
    </>
  );
}
