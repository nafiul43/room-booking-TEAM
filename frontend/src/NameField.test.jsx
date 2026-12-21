import { fireEvent, render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it } from "vitest";
import NameField, { useNameField } from "./NameField.jsx";

function Harness() {
  const field = useNameField();
  return (
    <>
      <NameField {...field.props} />
      <button onClick={() => field.requireName()}>Needs a name</button>
    </>
  );
}

function typeInto(input, value) {
  fireEvent.change(input, { target: { value } });
}

describe("NameField", () => {
  beforeEach(() => localStorage.clear());

  it("saves a typed name in the browser, fills it after a reload and removes it when cleared", () => {
    const first = render(<Harness />);
    typeInto(screen.getByLabelText("Your name"), "  Ann ");
    expect(localStorage.getItem("roombooker.name")).toBe("Ann");
    first.unmount();

    render(<Harness />);
    const again = screen.getByLabelText("Your name");
    expect(again).toHaveValue("Ann");
    typeInto(again, "");
    expect(localStorage.getItem("roombooker.name")).toBeNull();
  });

  it("with no name, the check answers no, shows the error and moves focus to the field", () => {
    render(<Harness />);
    expect(screen.queryByText("Enter your name first")).not.toBeInTheDocument();
    fireEvent.click(screen.getByRole("button", { name: "Needs a name" }));
    expect(screen.getByText("Enter your name first")).toBeInTheDocument();
    expect(screen.getByLabelText("Your name")).toHaveFocus();
    typeInto(screen.getByLabelText("Your name"), "Bo");
    expect(screen.queryByText("Enter your name first")).not.toBeInTheDocument();
  });
});
