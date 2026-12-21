import { fireEvent, render, screen, within } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import MyBookingsSection from "./MyBookingsSection.jsx";

function answer(status, body) {
  return {
    ok: status >= 200 && status < 300,
    status,
    json: () => (body === undefined ? Promise.reject(new Error("no body")) : Promise.resolve(body)),
  };
}

const ORCHID = {
  id: 7,
  room_id: 1,
  room_name: "Orchid",
  user_name: "Ann",
  start: "2099-01-05T10:00",
  end: "2099-01-05T11:00",
};

describe("MyBookingsSection", () => {
  beforeEach(() => localStorage.clear());
  afterEach(() => vi.unstubAllGlobals());

  it("with no name says so and asks for nothing", () => {
    const fetchFake = vi.fn();
    vi.stubGlobal("fetch", fetchFake);
    render(<MyBookingsSection name="" />);
    expect(screen.getByText("Enter your name to see your bookings.")).toBeInTheDocument();
    expect(fetchFake).not.toHaveBeenCalled();
  });

  it("says Loading while it waits and then that there are no upcoming bookings", async () => {
    localStorage.setItem("roombooker.name", "Ann");
    vi.stubGlobal("fetch", vi.fn(() => Promise.resolve(answer(200, []))));
    render(<MyBookingsSection name="Ann" />);
    expect(screen.getByText("Loading your bookings...")).toBeInTheDocument();
    expect(await screen.findByText("You have no upcoming bookings.")).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("lists room, day, start and end with a Cancel button on each row", async () => {
    localStorage.setItem("roombooker.name", "Ann");
    vi.stubGlobal("fetch", vi.fn(() => Promise.resolve(answer(200, [ORCHID]))));
    render(<MyBookingsSection name="Ann" />);
    const row = await screen.findByTestId("booking-row");
    expect(within(row).getByText("Orchid")).toBeInTheDocument();
    expect(within(row).getByText("Mon 5 Jan")).toBeInTheDocument();
    expect(within(row).getByText("10:00")).toBeInTheDocument();
    expect(within(row).getByText("11:00")).toBeInTheDocument();
    expect(within(row).getByRole("button", { name: "Cancel" })).toBeInTheDocument();
  });

  it("asks before cancelling, sends nothing until confirm, then cancels and reads the list again", async () => {
    localStorage.setItem("roombooker.name", "Ann");
    let listed = 0;
    const fetchFake = vi.fn((path, options) => {
      if (options.method === "DELETE") return Promise.resolve(answer(204));
      listed += 1;
      return Promise.resolve(answer(200, listed === 1 ? [ORCHID] : []));
    });
    vi.stubGlobal("fetch", fetchFake);
    const onCancelled = vi.fn();
    render(<MyBookingsSection name="Ann" onCancelled={onCancelled} />);

    fireEvent.click(await screen.findByRole("button", { name: "Cancel" }));
    expect(screen.getByRole("dialog")).toHaveTextContent(
      "Cancel your booking of Orchid on Mon 5 Jan, 10:00 to 11:00?",
    );
    expect(fetchFake.mock.calls.filter(([, o]) => o.method === "DELETE")).toHaveLength(0);

    fireEvent.click(screen.getByRole("button", { name: "Cancel booking" }));
    expect(await screen.findByText("You have no upcoming bookings.")).toBeInTheDocument();
    const sent = fetchFake.mock.calls.find(([, o]) => o.method === "DELETE");
    expect(sent[0]).toBe("/api/v1/bookings/7");
    expect(sent[1].headers["X-User"]).toBe("Ann");
    expect(listed).toBe(2);
    expect(onCancelled).toHaveBeenCalledTimes(1);
  });

  it("shows the detail of a refusal in an alert inside the section and keeps the row", async () => {
    localStorage.setItem("roombooker.name", "Ann");
    vi.stubGlobal(
      "fetch",
      vi.fn((path, options) =>
        Promise.resolve(
          options.method === "DELETE"
            ? answer(404, { detail: "That booking has already ended." })
            : answer(200, [ORCHID]),
        ),
      ),
    );
    render(<MyBookingsSection name="Ann" />);
    fireEvent.click(await screen.findByRole("button", { name: "Cancel" }));
    fireEvent.click(screen.getByRole("button", { name: "Cancel booking" }));
    const alert = await screen.findByRole("alert");
    expect(alert).toHaveTextContent("That booking has already ended.");
    expect(screen.getByTestId("section-my-bookings-body")).toContainElement(alert);
    expect(screen.getByTestId("booking-row")).toBeInTheDocument();
  });

  it("says API not reachable when the API cannot be reached", async () => {
    localStorage.setItem("roombooker.name", "Ann");
    vi.stubGlobal("fetch", vi.fn(() => Promise.reject(new TypeError("Failed to fetch"))));
    render(<MyBookingsSection name="Ann" />);
    expect(await screen.findByRole("alert")).toHaveTextContent("API not reachable");
  });

  it("reads the list again when the name changes", async () => {
    localStorage.setItem("roombooker.name", "Ann");
    const fetchFake = vi.fn(() => Promise.resolve(answer(200, [])));
    vi.stubGlobal("fetch", fetchFake);
    const { rerender } = render(<MyBookingsSection name="Ann" />);
    await screen.findByText("You have no upcoming bookings.");

    localStorage.setItem("roombooker.name", "Bob");
    rerender(<MyBookingsSection name="Bob" />);
    await screen.findByText("You have no upcoming bookings.");
    const names = fetchFake.mock.calls.map(([, options]) => options.headers["X-User"]);
    expect(names).toEqual(["Ann", "Bob"]);
  });
});
