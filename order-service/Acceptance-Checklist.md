# Acceptance review

- Successful transition from pending to cancelled returns the resulting Order.
- Exactly one cancellation message is recorded with the correct recipient and ID.
- Repeated cancellation returns the same order without an extra message.
- Shipped and other disallowed states raise InvalidOrderStateError without changes.
- Unknown IDs raise OrderNotFoundError and do not record a message.
- Existing read behavior still works.
- Tests check behavior and failure paths, not just implementation details.
- The spec and actual change stay inside the agreed non-goals.
- The handoff records actual commands, results and remaining limitations.

Use Business-Rules.md as the requirement source. This checklist is not a solution.
