# Cancellation specification — planning scaffold

Status: NOT AGREED. Read the code before filling this in.

## Goal
Add cancellation to the local OrderService.

## Decisions to clarify
Which states can be cancelled? What happens on repeated cancellation?
What happens for an unknown ID? When should the notification be recorded?

## Acceptance criteria
Record the agreed observable behavior here, including edge cases.

## Non-goals
No HTTP routing, real email, database, payment refunds or unrelated refactoring.
