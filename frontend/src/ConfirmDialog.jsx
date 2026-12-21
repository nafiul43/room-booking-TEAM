import { useEffect, useId, useRef } from "react";

// The one confirmation dialog, shared by Cancel and Remove (BR4.10). Nothing is sent until
// confirm. Focus moves in (to Keep, the safe choice) and goes back to `opener`, the button it
// came from, when the dialog closes. Escape and Keep both close it without confirming.
export default function ConfirmDialog({ text, confirmLabel, onConfirm, onKeep, opener = null }) {
  const keepRef = useRef(null);
  const confirmRef = useRef(null);
  const textId = useId();

  useEffect(() => {
    const before = opener || document.activeElement;
    keepRef.current.focus();
    return () => {
      if (before && typeof before.focus === "function") before.focus();
    };
  }, [opener]);

  function onKeyDown(event) {
    if (event.key === "Escape") {
      event.stopPropagation();
      onKeep();
    } else if (event.key === "Tab") {
      // Keep focus inside the dialog: two buttons, so Tab simply swaps between them.
      const target = document.activeElement === keepRef.current ? confirmRef : keepRef;
      event.preventDefault();
      target.current.focus();
    }
  }

  return (
    <div className="dialog-backdrop">
      <div
        className="dialog"
        role="dialog"
        aria-modal="true"
        aria-describedby={textId}
        onKeyDown={onKeyDown}
      >
        <p id={textId}>{text}</p>
        <div className="dialog-actions">
          <button type="button" ref={confirmRef} className="danger" onClick={onConfirm}>
            {confirmLabel}
          </button>
          <button type="button" ref={keepRef} onClick={onKeep}>
            Keep
          </button>
        </div>
      </div>
    </div>
  );
}
