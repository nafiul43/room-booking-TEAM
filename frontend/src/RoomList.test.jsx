import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import RoomList from "./RoomList.jsx";

describe("RoomList", () => {
  it("shows Loading rooms... while the request is in progress", () => {
    render(<RoomList status="loading" rooms={[]} detail="" onRetry={() => {}} />);
    expect(screen.getByText("Loading rooms...")).toBeInTheDocument();
  });

  it("shows a table of name and capacity when rooms are returned", () => {
    const rooms = [
      { id: 1, name: "Orchid", capacity: 8 },
      { id: 2, name: "Lily", capacity: 4 },
    ];
    render(<RoomList status="populated" rooms={rooms} detail="" onRetry={() => {}} />);
    expect(screen.getByRole("columnheader", { name: "Name" })).toBeInTheDocument();
    expect(screen.getByRole("columnheader", { name: "Capacity" })).toBeInTheDocument();
    expect(screen.getByRole("cell", { name: "Orchid" })).toBeInTheDocument();
    expect(screen.getByRole("cell", { name: "4" })).toBeInTheDocument();
    expect(screen.getAllByTestId("room-row")).toHaveLength(2);
  });

  it("shows its own empty message when there are no rooms", () => {
    render(<RoomList status="empty" rooms={[]} detail="" onRetry={() => {}} />);
    expect(screen.getByText("No rooms yet. Add the first room below.")).toBeInTheDocument();
    expect(screen.queryByRole("table")).not.toBeInTheDocument();
  });

  it("shows the failure with its detail and a Try again button that retries", () => {
    const onRetry = vi.fn();
    render(<RoomList status="error" rooms={[]} detail="Database is down." onRetry={onRetry} />);
    expect(screen.getByTestId("error-message")).toHaveTextContent(
      "Could not load rooms: Database is down.",
    );
    fireEvent.click(screen.getByRole("button", { name: "Try again" }));
    expect(onRetry).toHaveBeenCalledTimes(1);
  });
});

describe("RoomList remove", () => {
  const room = (count) => ({ id: 1, name: "Orchid", capacity: 8, upcoming_bookings: count });

  function renderWith(rooms, onRemove = () => Promise.resolve()) {
    render(
      <RoomList status="populated" rooms={rooms} detail="" onRetry={() => {}} onRemove={onRemove} />,
    );
  }

  it("has a Remove button on each room and the dialog states the count", () => {
    renderWith([room(2), { id: 2, name: "Lily", capacity: 4, upcoming_bookings: 0 }]);
    const buttons = screen.getAllByRole("button", { name: /^Remove/ });
    expect(buttons).toHaveLength(2);

    fireEvent.click(buttons[0]);
    expect(screen.getByRole("dialog")).toHaveTextContent(
      "Remove Orchid? 2 upcoming bookings will be cancelled. Past bookings are kept as history.",
    );
    fireEvent.click(screen.getByRole("button", { name: "Keep" }));

    fireEvent.click(buttons[1]);
    expect(screen.getByRole("dialog")).toHaveTextContent(
      "Remove Lily? Past bookings are kept as history.",
    );
    expect(screen.getByRole("dialog")).not.toHaveTextContent("cancelled");
  });

  it("says upcoming booking in the singular for one", () => {
    renderWith([room(1)]);
    fireEvent.click(screen.getByRole("button", { name: /^Remove/ }));
    expect(screen.getByRole("dialog")).toHaveTextContent(
      "Remove Orchid? 1 upcoming booking will be cancelled. Past bookings are kept as history.",
    );
  });

  it("removes only after confirm, and shows the detail of a refusal", async () => {
    const onRemove = vi.fn(() => Promise.reject(new Error("Room not found.")));
    renderWith([room(0)], onRemove);
    fireEvent.click(screen.getByRole("button", { name: /^Remove/ }));
    expect(onRemove).not.toHaveBeenCalled();

    fireEvent.click(screen.getByRole("button", { name: "Remove room" }));
    expect(onRemove).toHaveBeenCalledWith(expect.objectContaining({ id: 1 }));
    expect(await screen.findByTestId("error-message")).toHaveTextContent("Room not found.");
    expect(screen.queryByRole("dialog")).toBeNull();
  });
});
