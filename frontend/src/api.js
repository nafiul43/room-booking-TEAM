import { getName } from "./nameStore.js";

export const NETWORK_ERROR = "Could not reach the server. Please try again.";
const FALLBACK_ERROR = "Something went wrong. Please try again.";

// Sends a request with X-User (percent-encoded) when a name exists. Resolves with the
// parsed JSON body, or throws an Error whose message is the answer's `detail` text.
export async function apiRequest(path, { method = "GET", body } = {}) {
  const headers = {};
  const name = getName();
  if (name) headers["X-User"] = encodeURIComponent(name);
  const options = { method, headers };
  if (body !== undefined) {
    headers["Content-Type"] = "application/json";
    options.body = JSON.stringify(body);
  }

  let response;
  try {
    response = await fetch(path, options);
  } catch {
    throw new Error(NETWORK_ERROR);
  }

  let data = null;
  try {
    data = await response.json();
  } catch {
    // An answer without a JSON body is handled below.
  }
  if (!response.ok) {
    const failure = new Error(data && typeof data.detail === "string" ? data.detail : FALLBACK_ERROR);
    failure.status = response.status; // lets a caller tell a 409 from other refusals
    throw failure;
  }
  return data;
}
