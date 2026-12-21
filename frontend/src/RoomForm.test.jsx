import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import RoomForm from "./RoomForm.jsx";

function answer(status, body) {
  return { ok: status >= 200 && status < 300, status, json: () => Promise.resolve(body) };
}

function fill(name, capacity) {
  fireEvent.change(screen.getByLabelText("Room name"), { target: { value: name } });
  fireEvent.change(screen.getByLabelText("Capacity"), { target: { value: capacity } });
}

describe("RoomForm", () => {
  beforeEach(() => localStorage.clear());
  afterEach(() => vi.unstubAllGlobals());

  it("shows Adding... while waiting, then clears, says Added <name>. and tells the parent", async () => {
    let finish;
    vi.stubGlobal(
      "fetch",
      vi.fn(() => new Promise((resolve) => (finish = resolve))),
    );
    const onAdded = vi.fn();
    render(<RoomForm onAdded={onAdded} />);
    fill("Orchid", "8");
    fireEvent.click(screen.getByRole("button", { name: "Add room" }));

    const busy = await screen.findByRole("button", { name: "Adding..." });
    expect(busy).toBeDisabled();
    const sent = fetch.mock.calls[0];
    expect(sent[0]).toBe("/api/v1/rooms");
    expect(JSON.parse(sent[1].body)).toEqual({ name: "Orchid", capacity: 8 });

    finish(answer(201, { id: 1, name: "Orchid", capacity: 8 }));
    expect(await screen.findByText("Added Orchid.")).toBeInTheDocument();
    expect(screen.getByLabelText("Room name")).toHaveValue("");
    expect(screen.getByLabelText("Capacity")).toHaveValue(null);
    expect(onAdded).toHaveBeenCalledTimes(1);
    expect(screen.getByRole("button", { name: "Add room" })).toBeEnabled();
  });

  it("on a name refusal shows the detail as an alert, keeps the values and focuses the name", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(() =>
        Promise.resolve(answer(409, { detail: 'A room named "Orchid" already exists.' })),
      ),
    );
    render(<RoomForm onAdded={() => {}} />);
    fill("Orchid", "8");
    fireEvent.click(screen.getByRole("button", { name: "Add room" }));

    const alert = await screen.findByRole("alert");
    expect(alert).toHaveTextContent('A room named "Orchid" already exists.');
    expect(screen.getByLabelText("Room name")).toHaveValue("Orchid");
    expect(screen.getByLabelText("Capacity")).toHaveValue(8);
    expect(screen.getByLabelText("Room name")).toHaveFocus();
  });

  it("on a capacity refusal focuses the capacity field", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(() =>
        Promise.resolve(
          answer(400, { detail: "Capacity must be a whole number from 1 to 2147483647." }),
        ),
      ),
    );
    render(<RoomForm onAdded={() => {}} />);
    fill("Orchid", "0");
    fireEvent.click(screen.getByRole("button", { name: "Add room" }));
    await waitFor(() => expect(screen.getByLabelText("Capacity")).toHaveFocus());
    expect(screen.getByRole("alert")).toHaveTextContent("Capacity must be a whole number");
    expect(screen.getByLabelText("Room name")).toHaveValue("Orchid");
  });
});
