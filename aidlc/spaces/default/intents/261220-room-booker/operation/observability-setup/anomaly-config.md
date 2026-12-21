# Anomaly Detection Configuration

Not applicable. Anomaly detection needs a metrics history and a service that learns from it, and there is neither: no metrics store, no cloud account, and traffic of a handful of requests a day, too little for a model to learn from. Fixed thresholds in `alarms.md` are used instead.

Revisit this if the tool moves to a cloud with a metrics service and real traffic.

## Sources

- `performance-design.md`, `security-design.md` and `reliability-design.md` (nfr-design, each Unit): the signals that exist
- `monitoring-design.md` and `infrastructure-specification.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `alarms.md` and `slo-config.md` of this stage

## Assumptions & Open Questions

- [assumption] Traffic stays small enough that fixed thresholds are enough.
