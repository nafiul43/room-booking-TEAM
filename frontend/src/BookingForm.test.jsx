import { fireEvent, render, screen, within } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import BookingForm from "./BookingForm.jsx";

const ROOMS = [
  { id: 1, name: "Orchid", capacity: 8 },
  { id: 2, name: "Lily", capacity: 4 },
];

function answer(status, body) {
  return { ok: status >= 200 && status < 300, status, json: () => Promise.resolve(body) };
}

function pick(label, value) {
  fireEvent.change(screen.getByLabelText(label), { target: { value } });
}

function setUp(props = {}) {
  const requireName = props.requireName || vi.fn(() => true);
  render(<BookingForm rooms={ROOMS} requireName={requireName} {...props} />);
  pick("Date", "2099-01-05");
  return requireName;
}

describe("BookingForm", () => {
  beforeEach(() => localStorage.setItem("roombooker.name", "Ann"));
  afterEach(() => {
    vi.unstubAllGlobals();
    localStorage.clear();
  });

  it("lists starts 08:00 to 17:30 and ends only after the chosen start", () => {
    setUp();
    const starts = within(screen.getByLabelText("Start")).getAllByRole("option");
    expect(starts.map((o) => o.value)).toEqual(
      expect.arrayContaining(["08:00", "12:30", "17:30"]),
    );
    expect(starts).toHaveLength(20);
    pick("Start", "17:30");
    const ends = within(screen.getByLabelText("End")).getAllByRole("option");
    expect(ends.map((o) => o.value)).toEqual(["18:00"]);
    pick("Start", "08:00");
    const longer = within(screen.getByLabelText("End")).getAllByRole("option");
    expect(longer[0].value).toBe("08:30");
    expect(longer[longer.length - 1].value).toBe("18:00");
  });

  it("shows a hint and disables Book on a weekend, and enables it on a weekday", () => {
    setUp();
    expect(screen.getByRole("button", { name: "Book" })).toBeEnabled();
    pick("Date", "2099-01-03");
    expect(screen.getByTestId("booking-weekend")).toHaveTextContent(
      "Rooms can be booked Monday to Friday.",
    );
    expect(screen.getByRole("button", { name: "Book" })).toBeDisabled();
    pick("Date", "2099-01-05");
    expect(screen.queryByTestId("booking-weekend")).toBeNull();
    expect(screen.getByRole("button", { name: "Book" })).toBeEnabled();
  });

  it("with no rooms disables the form and says Add a room first.", () => {
    render(<BookingForm rooms={[]} requireName={() => true} />);
    expect(screen.getByText("Add a room first.")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Book" })).toBeDisabled();
    expect(screen.getByLabelText("Room")).toBeDisabled();
  });

  it("with no name sends nothing", () => {
    vi.stubGlobal("fetch", vi.fn());
    const requireName = vi.fn(() => false);
    setUp({ requireName });
    fireEvent.click(screen.getByRole("button", { name: "Book" }));
    expect(requireName).toHaveBeenCalledTimes(1);
    expect(fetch).not.toHaveBeenCalled();
  });

  it("reads Booking... and is disabled while waiting, then says what was booked", async () => {
    let finish;
    vi.stubGlobal(
      "fetch",
      vi.fn(() => new Promise((resolve) => (finish = resolve))),
    );
    setUp();
    pick("Room", "2");
    pick("Start", "10:00");
    pick("End", "11:00");
    fireEvent.click(screen.getByRole("button", { name: "Book" }));

    const busy = await screen.findByRole("button", { name: "Booking..." });
    expect(busy).toBeDisabled();
    const [path, options] = fetch.mock.calls[0];
    expect(path).toBe("/api/v1/bookings");
    expect(options.method).toBe("POST");
    // Local times with no time zone (NFR3).
    expect(JSON.parse(options.body)).toEqual({
      room_id: 2,
      start: "2099-01-05T10:00",
      end: "2099-01-05T11:00",
    });

    finish(
      answer(201, {
        id: 9,
        room_id: 2,
        room_name: "Lily",
        user_name: "Ann",
        start: "2099-01-05T10:00",
        end: "2099-01-05T11:00",
      }),
    );
    expect(await screen.findByText("Booked Lily, Mon 5 Jan 10:00 to 11:00.")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Book" })).toBeEnabled();
  });

  it("shows a 409 in the conflict alert and any other refusal as an alert, keeping the picks", async () => {
    const detail = "Orchid is already booked from 10:00 to 11:00 on Mon 5 Jan.";
    vi.stubGlobal(
      "fetch",
      vi
        .fn()
        .mockResolvedValueOnce(answer(409, { detail }))
        .mockResolvedValueOnce(answer(400, { detail: "The start is in the past." })),
    );
    setUp();
    pick("Start", "10:00");
    pick("End", "11:00");
    fireEvent.click(screen.getByRole("button", { name: "Book" }));

    const conflict = await screen.findByTestId("booking-conflict");
    expect(within(conflict).getByRole("alert")).toHaveTextContent(detail);
    expect(screen.getByLabelText("Start")).toHaveValue("10:00");
    expect(screen.getByLabelText("End")).toHaveValue("11:00");
    expect(screen.getByLabelText("Date")).toHaveValue("2099-01-05");

    pick("End", "11:30"); // changing a pick clears the message
    expect(screen.queryByTestId("booking-conflict")).toBeNull();
    fireEvent.click(screen.getByRole("button", { name: "Book" }));
    expect(await screen.findByRole("alert")).toHaveTextContent("The start is in the past.");
    expect(screen.queryByTestId("booking-conflict")).toBeNull();
    expect(screen.getByLabelText("End")).toHaveValue("11:30");
  });
});
