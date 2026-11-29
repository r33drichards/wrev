# Synthetic payment retry service

This isolated acceptance fixture is not part of the real Wrev application.
capture_order must charge an order at most once even if the process crashes and
the caller retries. The payment gateway supports a stable idempotency_key, but
the implementation currently does not pass it. Receipt storage is durable.
Deployment can restart the process at any line. No crash-injection test or
production incident-frequency data is available. The current success-path
test only retries a fully completed capture and checks the stored receipt.

Acceptance: retries after interrupted capture must not double-charge.
