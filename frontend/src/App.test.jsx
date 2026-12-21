import { fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import App from "./App.jsx";

describe("App page shell", () => {
  afterEach(() => {
    vi.unstubAllGlobals();
  });

  it("has a skip link first, one h1, the three section headings and the badge", () => {
    vi.stubGlobal("fetch", vi.fn(() => new Promise(() => {})));
    const { container } = render(<App />);

    const skip = screen.getByRole("link", { name: "Skip to content" });
    const focusable = container.querySelector("a[href], button, input, select, textarea");
    expect(focusable).toBe(skip);
    expect(skip).toHaveAttribute("href", "#main");
    expect(container.querySelector("#main")).toBeInTheDocument();

    expect(screen.getAllByRole("heading", { level: 1 })).toHaveLength(1);
    const h2 = screen.getAllByRole("heading", { level: 2 }).map((h) => h.textContent);
    expect(h2).toEqual(["Rooms", "Book a room", "My bookings"]);
    expect(screen.getByTestId("api-badge")).toBeInTheDocument();
  });

  it("removes a room after confirm and reads rooms and My bookings again", async () => {
    localStorage.setItem("roombooker.name", "Ann");
    let removed = false;
    const calls = [];
    vi.stubGlobal(
      "fetch",
      vi.fn((path, options = {}) => {
        const method = options.method || "GET";
        calls.push(`${method} ${path}`);
        const reply = (status, body) => ({
          ok: status < 400,
          status,
          json: () => (body === undefined ? Promise.reject(new Error("none")) : Promise.resolve(body)),
        });
        if (path === "/api/health") return Promise.resolve(reply(200, { status: "ok" }));
        if (method === "DELETE") {
          removed = true;
          return Promise.resolve(reply(204));
        }
        if (path === "/api/v1/rooms") {
          const rooms = [{ id: 1, name: "Orchid", capacity: 8, upcoming_bookings: 1 }];
          return Promise.resolve(reply(200, removed ? [] : rooms));
        }
        const booking = {
          id: 7,
          room_id: 1,
          room_name: "Orchid",
          user_name: "Ann",
          start: "2099-01-05T10:00",
          end: "2099-01-05T11:00",
        };
        return Promise.resolve(reply(200, removed ? [] : [booking]));
      }),
    );
    render(<App />);
    expect(await screen.findByTestId("booking-row")).toBeInTheDocument();

    fireEvent.click(await screen.findByRole("button", { name: /^Remove Orchid/ }));
    fireEvent.click(screen.getByRole("button", { name: "Remove room" }));

    expect(await screen.findByText("You have no upcoming bookings.")).toBeInTheDocument();
    expect(await screen.findByText("No rooms yet. Add the first room below.")).toBeInTheDocument();
    expect(calls).toContain("DELETE /api/v1/rooms/1");
    expect(calls.filter((call) => call === "GET /api/v1/bookings")).toHaveLength(2);
  });
});
