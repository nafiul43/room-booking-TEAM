// The one place that shows the `detail` message of an API error (BR1.5).
export default function ErrorMessage({ detail }) {
  if (!detail) return null;
  return (
    <p className="error-message" role="alert" data-testid="error-message">
      <span className="error-icon" aria-hidden="true">
        !
      </span>{" "}
      {detail}
    </p>
  );
}
