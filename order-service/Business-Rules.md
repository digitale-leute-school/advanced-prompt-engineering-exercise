# Prepared business decisions for the teaching example

These are fictional workshop requirements, not inferred customer requirements.
Supply them after the agent identifies the open questions.

1. Implement `OrderService.cancel_order(order_id)` and return the resulting Order.
2. `pending` becomes `cancelled`; record one cancellation message in the local outbox.
3. `cancelled` is idempotent: return the same order; no duplicate message.
4. `shipped` and all other states raise `InvalidOrderStateError`; leave state unchanged.
5. Unknown IDs raise `OrderNotFoundError`; record no message.
6. Notify only on the successful transition; recipient and order ID must match.
7. Existing read behavior must still pass its tests.

Outbox failure, concurrency, persistent transactions, refunds and authorization
are outside this toy's scope. Do not present it as production-ready cancellation.
