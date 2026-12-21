import { useState } from "react";
import ApiBadge from "./ApiBadge.jsx";
import BookingSection from "./BookingSection.jsx";
import MyBookingsSection from "./MyBookingsSection.jsx";
import NameField, { useNameField } from "./NameField.jsx";
import RoomsSection from "./RoomsSection.jsx";

// Page shell: the Rooms, Book a room and My bookings sections, kept in step with each other.
export default function App() {
  // requireName is used by the booking action.
  const nameField = useNameField();
  const [roomsVersion, setRoomsVersion] = useState(0); // a room was added or removed
  const [bookedVersion, setBookedVersion] = useState(0); // a booking was made
  const [cancelledVersion, setCancelledVersion] = useState(0); // a booking was cancelled
  const bump = (setter) => () => setter((version) => version + 1);
  return (
    <>
      <a className="skip-link" href="#main" data-testid="skip-link">
        Skip to content
      </a>
      <header className="page-header">
        <h1>Room Booker</h1>
        <NameField {...nameField.props} />
        <ApiBadge />
      </header>
      <main id="main" className="page-main">
        <section aria-labelledby="rooms-heading" data-testid="section-rooms">
          <h2 id="rooms-heading">Rooms</h2>
          <RoomsSection
            onRoomAdded={bump(setRoomsVersion)}
            onRoomRemoved={bump(setRoomsVersion)}
            reloadKey={bookedVersion + cancelledVersion}
          />
        </section>
        <section aria-labelledby="booking-heading" data-testid="section-booking">
          <h2 id="booking-heading">Book a room</h2>
          <BookingSection
            requireName={nameField.requireName}
            reloadKey={roomsVersion}
            onBooked={bump(setBookedVersion)}
          />
        </section>
        <section aria-labelledby="my-bookings-heading" data-testid="section-my-bookings">
          <h2 id="my-bookings-heading">My bookings</h2>
          <MyBookingsSection
            name={nameField.props.value}
            reloadKey={roomsVersion + bookedVersion}
            onCancelled={bump(setCancelledVersion)}
          />
        </section>
      </main>
    </>
  );
}
