import { fireEvent, render, screen } from "@testing-library/react";
import { useState } from "react";
import { describe, expect, it, vi } from "vitest";
import ConfirmDialog from "./ConfirmDialog.jsx";

function Opener({ onConfirm }) {
  const [open, setOpen] = useState(false);
  const [opener, setOpener] = useState(null);
  return (
    <>
      <button
        type="button"
        onClick={(event) => {
          setOpener(event.currentTarget);
          setOpen(true);
        }}
      >
        Open
      </button>
      {open && (
        <ConfirmDialog
          text="Remove Orchid?"
          confirmLabel="Remove room"
          opener={opener}
          onConfirm={() => {
            onConfirm();
            setOpen(false);
          }}
          onKeep={() => setOpen(false)}
        />
      )}
    </>
  );
}

describe("ConfirmDialog", () => {
  it("opens with the given text and a confirm and a Keep button, sending nothing yet", () => {
    const onConfirm = vi.fn();
    render(<Opener onConfirm={onConfirm} />);
    fireEvent.click(screen.getByRole("button", { name: "Open" }));

    const dialog = screen.getByRole("dialog");
    expect(dialog).toHaveTextContent("Remove Orchid?");
    expect(screen.getByRole("button", { name: "Remove room" })).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Keep" })).toBeInTheDocument();
    expect(onConfirm).not.toHaveBeenCalled();

    fireEvent.click(screen.getByRole("button", { name: "Remove room" }));
    expect(onConfirm).toHaveBeenCalledTimes(1);
    expect(screen.queryByRole("dialog")).toBeNull();
  });

  it("moves focus into the dialog and back to the button it came from", () => {
    render(<Opener onConfirm={() => {}} />);
    const open = screen.getByRole("button", { name: "Open" });
    fireEvent.click(open);
    expect(screen.getByRole("dialog")).toContainElement(document.activeElement);

    fireEvent.click(screen.getByRole("button", { name: "Keep" }));
    expect(open).toHaveFocus();
  });

  it("closes on Escape without confirming", () => {
    const onConfirm = vi.fn();
    render(<Opener onConfirm={onConfirm} />);
    fireEvent.click(screen.getByRole("button", { name: "Open" }));
    fireEvent.keyDown(screen.getByRole("dialog"), { key: "Escape" });
    expect(screen.queryByRole("dialog")).toBeNull();
    expect(onConfirm).not.toHaveBeenCalled();
  });
});
