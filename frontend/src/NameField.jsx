import { useRef, useState } from "react";
import { getName, setName } from "./nameStore.js";

export const NAME_REQUIRED = "Enter your name first";

// State for the name field plus the check that name-needing actions call (BR2.7).
// requireName() answers whether a name is entered; with none it shows the error,
// moves focus to the field and answers false, and the caller then sends nothing.
export function useNameField() {
  const [value, setValue] = useState(getName());
  const [error, setError] = useState("");
  const inputRef = useRef(null);

  function onChange(next) {
    setValue(next);
    const saved = setName(next);
    if (saved) setError("");
  }

  function requireName() {
    if (getName()) {
      setError("");
      return true;
    }
    setError(NAME_REQUIRED);
    if (inputRef.current) inputRef.current.focus();
    return false;
  }

  return { props: { value, onChange, error, inputRef }, requireName };
}

export default function NameField({ value, onChange, error, inputRef }) {
  return (
    <div className="name-field">
      <label htmlFor="name-field-input">Your name</label>
      <input
        id="name-field-input"
        ref={inputRef}
        type="text"
        value={value}
        data-testid="name-field"
        autoComplete="name"
        aria-describedby="name-field-hint name-field-error"
        aria-invalid={error ? "true" : undefined}
        onChange={(event) => onChange(event.target.value)}
      />
      <span id="name-field-hint" className="hint">
        Used when you book or cancel.
      </span>
      <span id="name-field-error" className="field-error" data-testid="name-field-error">
        {error}
      </span>
    </div>
  );
}
