import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { apiRequest } from "./api.js";
import { setName } from "./nameStore.js";

function jsonResponse(status, body) {
  return { ok: status >= 200 && status < 300, status, json: () => Promise.resolve(body) };
}

describe("apiRequest", () => {
  beforeEach(() => localStorage.clear());
  afterEach(() => vi.unstubAllGlobals());

  it("sends X-User percent-encoded when a name exists and none when it does not", async () => {
    const fetchFake = vi.fn(() => Promise.resolve(jsonResponse(200, [])));
    vi.stubGlobal("fetch", fetchFake);

    await apiRequest("/api/v1/rooms");
    expect(fetchFake.mock.calls[0][1].headers["X-User"]).toBeUndefined();

    setName("Zoë Li");
    await apiRequest("/api/v1/rooms");
    expect(fetchFake.mock.calls[1][1].headers["X-User"]).toBe("Zo%C3%AB%20Li");
  });

  it("turns an error answer into an Error carrying its detail text", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(() => Promise.resolve(jsonResponse(409, { detail: 'A room named "Orchid" already exists.' }))),
    );
    await expect(apiRequest("/api/v1/rooms", { method: "POST", body: {} })).rejects.toThrow(
      'A room named "Orchid" already exists.',
    );
  });
});
