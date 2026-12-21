// The entered name, kept in the browser so a reload still has it (BR2.6).
const KEY = "roombooker.name";

export function getName() {
  try {
    return localStorage.getItem(KEY) || "";
  } catch {
    return "";
  }
}

// Saves the trimmed name; an empty name removes the saved one.
export function setName(value) {
  const name = (value || "").trim();
  try {
    if (name) localStorage.setItem(KEY, name);
    else localStorage.removeItem(KEY);
  } catch {
    // Storage may be blocked; the name then lasts only until the page closes.
  }
  return name;
}
