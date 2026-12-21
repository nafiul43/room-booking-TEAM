import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import ErrorMessage from "./ErrorMessage.jsx";

describe("ErrorMessage", () => {
  it("shows the detail text it is given and nothing when given none", () => {
    const { rerender } = render(<ErrorMessage detail="Made-up error from the server." />);
    expect(screen.getByTestId("error-message")).toHaveTextContent("Made-up error from the server.");
    expect(screen.getByRole("alert")).toBeInTheDocument();

    rerender(<ErrorMessage detail="" />);
    expect(screen.queryByTestId("error-message")).not.toBeInTheDocument();
    rerender(<ErrorMessage />);
    expect(screen.queryByTestId("error-message")).not.toBeInTheDocument();
  });
});
