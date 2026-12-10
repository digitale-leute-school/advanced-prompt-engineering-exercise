# OrderService starter

Fictional local teaching example, adapted to the shared OrderService scenario.
No HTTP endpoint is claimed: this demo implements the service method only.
Python 3.10+, standard library only. No installation or network needed.

Run `python3 -m unittest discover -s tests -v` from this directory.
Existing code can read orders. The task is to add `cancel_order(order_id)`.
`NotificationOutbox` records messages locally; it sends no real email.
The accepted business rules will be supplied after the planning prompt.
