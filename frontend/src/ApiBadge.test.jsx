import { act, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import ApiBadge from "./ApiBadge.jsx";

function answer(status, body) {
  return Promise.resolve({
    ok: status >= 200 && status < 300,
    status,
    json: () => Promise.resolve(body),
  });
}

describe("ApiBadge", () => {
  beforeEach(() => {
    vi.useFakeTimers();
  });

  afterEach(() => {
    vi.useRealTimers();
    vi.unstubAllGlobals();
  });

  it("reads Checking API... first, then API connected after a good answer", async () => {
    const fetchMock = vi.fn(() => answer(200, { status: "ok" }));
    vi.stubGlobal("fetch", fetchMock);
    render(<ApiBadge />);
    expect(screen.getByTestId("api-badge")).toHaveTextContent("Checking API...");
    await act(async () => {});
    expect(screen.getByTestId("api-badge")).toHaveTextContent("API connected");
    expect(fetchMock).toHaveBeenCalledTimes(1);
    expect(fetchMock.mock.calls[0][0]).toBe("/api/health");
  });

  it("reads API not reachable when the request fails", async () => {
    vi.stubGlobal("fetch", vi.fn(() => Promise.reject(new TypeError("refused"))));
    render(<ApiBadge />);
    await act(async () => {});
    expect(screen.getByTestId("api-badge")).toHaveTextContent("API not reachable");
  });

  it("reads API not reachable for a non-200 answer or a wrong body", async () => {
    vi.stubGlobal("fetch", vi.fn(() => answer(500, { detail: "x" })));
    const first = render(<ApiBadge />);
    await act(async () => {});
    expect(screen.getByTestId("api-badge")).toHaveTextContent("API not reachable");
    first.unmount();

    vi.stubGlobal("fetch", vi.fn(() => answer(200, { status: "nope" })));
    render(<ApiBadge />);
    await act(async () => {});
    expect(screen.getByTestId("api-badge")).toHaveTextContent("API not reachable");
  });

  it("reads API not reachable and aborts when no answer comes within 2 seconds", async () => {
    let signal;
    vi.stubGlobal(
      "fetch",
      vi.fn((url, options) => {
        signal = options.signal;
        return new Promise((resolve, reject) => {
          options.signal.addEventListener("abort", () =>
            reject(new DOMException("aborted", "AbortError")),
          );
        });
      }),
    );
    render(<ApiBadge />);
    await act(async () => {
      await vi.advanceTimersByTimeAsync(1999);
    });
    expect(screen.getByTestId("api-badge")).toHaveTextContent("Checking API...");
    await act(async () => {
      await vi.advanceTimersByTimeAsync(2);
    });
    expect(signal.aborted).toBe(true);
    expect(screen.getByTestId("api-badge")).toHaveTextContent("API not reachable");
  });

  it("makes one health request per load, with no retry", async () => {
    const fetchMock = vi.fn(() => Promise.reject(new TypeError("refused")));
    vi.stubGlobal("fetch", fetchMock);
    render(<ApiBadge />);
    await act(async () => {
      await vi.advanceTimersByTimeAsync(10000);
    });
    expect(fetchMock).toHaveBeenCalledTimes(1);
  });
});
