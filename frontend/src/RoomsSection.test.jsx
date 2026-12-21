import { fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import RoomsSection from "./RoomsSection.jsx";

function answer(status, body) {
  return { ok: status >= 200 && status < 300, status, json: () => Promise.resolve(body) };
}

describe("RoomsSection", () => {
  beforeEach(() => localStorage.clear());
  afterEach(() => vi.unstubAllGlobals());

  it("loads the list, then adds a room and reloads the list", async () => {
    const orchid = { id: 1, name: "Orchid", capacity: 8 };
    let listCalls = 0;
    vi.stubGlobal(
      "fetch",
      vi.fn((path, options) => {
        if (options.method === "POST") return Promise.resolve(answer(201, orchid));
        listCalls += 1;
        return Promise.resolve(answer(200, listCalls === 1 ? [] : [orchid]));
      }),
    );
    render(<RoomsSection />);
    expect(screen.getByText("Loading rooms...")).toBeInTheDocument();
    expect(
      await screen.findByText("No rooms yet. Add the first room below."),
    ).toBeInTheDocument();

    fireEvent.change(screen.getByLabelText("Room name"), { target: { value: "Orchid" } });
    fireEvent.change(screen.getByLabelText("Capacity"), { target: { value: "8" } });
    fireEvent.click(screen.getByRole("button", { name: "Add room" }));

    expect(await screen.findByRole("cell", { name: "Orchid" })).toBeInTheDocument();
    expect(screen.getByText("Added Orchid.")).toBeInTheDocument();
    expect(listCalls).toBe(2);
  });

  it("shows the load failure and recovers with Try again", async () => {
    let calls = 0;
    vi.stubGlobal(
      "fetch",
      vi.fn(() => {
        calls += 1;
        return Promise.resolve(
          calls === 1
            ? answer(500, { detail: "Something went wrong on the server. Please try again." })
            : answer(200, [{ id: 3, name: "Lily", capacity: 4 }]),
        );
      }),
    );
    render(<RoomsSection />);
    expect(await screen.findByTestId("error-message")).toHaveTextContent(
      "Could not load rooms: Something went wrong on the server. Please try again.",
    );
    fireEvent.click(screen.getByRole("button", { name: "Try again" }));
    expect(await screen.findByRole("cell", { name: "Lily" })).toBeInTheDocument();
  });
});
