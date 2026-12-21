import { useEffect, useState } from "react";

const TIMEOUT_MS = 2000;

const LABELS = {
  checking: { icon: "…", text: "Checking API..." },
  connected: { icon: "✓", text: "API connected" },
  "not-reachable": { icon: "!", text: "API not reachable" },
};

// One health check per page load, with a 2 second limit and no retry (BR1.2 to BR1.4).
export default function ApiBadge() {
  const [state, setState] = useState("checking");

  useEffect(() => {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);
    let active = true;

    fetch("/api/health", { signal: controller.signal })
      .then((response) => (response.status === 200 ? response.json() : null))
      .then((body) => {
        if (active) setState(body && body.status === "ok" ? "connected" : "not-reachable");
      })
      .catch(() => {
        if (active) setState("not-reachable");
      })
      .finally(() => clearTimeout(timer));

    return () => {
      active = false;
      clearTimeout(timer);
      controller.abort();
    };
  }, []);

  const { icon, text } = LABELS[state];
  return (
    <span className={`badge badge-${state}`} role="status" data-testid="api-badge">
      <span className="badge-icon" aria-hidden="true">
        {icon}
      </span>
      {text}
    </span>
  );
}
