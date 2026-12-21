import { fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import BookingSection from "./BookingSection.jsx";
import NameField, { useNameField } from "./NameField.jsx";

function answer(status, body) {
  return { ok: status >= 200 && status < 300, status, json: () => Promise.resolve(body) };
}

function Page() {
  const nameField = useNameField();
  return (
    <>
      <NameField {...nameField.props} />
      <BookingSection requireName={nameField.requireName} />
    </>
  );
}

describe("BookingSection", () => {
  beforeEach(() => localStorage.clear());
  afterEach(() => vi.unstubAllGlobals());

  it("with no rooms says Add a room first., and loads the rooms into the form otherwise", async () => {
    vi.stubGlobal("fetch", vi.fn(() => Promise.resolve(answer(200, []))));
    const { unmount } = render(<BookingSection requireName={() => true} />);
    expect(await screen.findByText("Add a room first.")).toBeInTheDocument();
    unmount();

    vi.stubGlobal(
      "fetch",
      vi.fn(() => Promise.resolve(answer(200, [{ id: 1, name: "Orchid", capacity: 8 }]))),
    );
    render(<BookingSection requireName={() => true} />);
    expect(await screen.findByRole("option", { name: "Orchid" })).toBeInTheDocument();
    expect(screen.queryByText("Add a room first.")).toBeNull();
  });

  it("with no name shows Enter your name first under the name, focuses it and sends nothing", async () => {
    const fetchFake = vi.fn((path, options) =>
      Promise.resolve(
        options.method === "POST"
          ? answer(201, {})
          : answer(200, [{ id: 1, name: "Orchid", capacity: 8 }]),
      ),
    );
    vi.stubGlobal("fetch", fetchFake);
    render(<Page />);
    await screen.findByRole("option", { name: "Orchid" });
    fireEvent.change(screen.getByLabelText("Date"), { target: { value: "2099-01-05" } });
    fireEvent.click(screen.getByRole("button", { name: "Book" }));

    expect(screen.getByTestId("name-field-error")).toHaveTextContent("Enter your name first");
    expect(screen.getByLabelText("Your name")).toHaveFocus();
    expect(fetchFake.mock.calls.filter(([, options]) => options.method === "POST")).toHaveLength(0);
  });
});
