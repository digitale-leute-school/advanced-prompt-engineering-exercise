"""Small in-memory OrderService for a local teaching exercise."""
from dataclasses import dataclass


@dataclass
class Order:
    id: int
    email: str
    status: str = 'pending'


class OrderNotFoundError(Exception):
    pass


class InvalidOrderStateError(Exception):
    pass


class OrderRepository:
    def __init__(self, orders):
        self.orders = {order.id: order for order in orders}

    def get(self, order_id):
        if order_id not in self.orders:
            raise OrderNotFoundError(order_id)
        return self.orders[order_id]


class NotificationOutbox:
    def __init__(self):
        self.messages = []

    def send_cancellation(self, order):
        self.messages.append({'to': order.email, 'order_id': order.id,
                              'subject': 'Order cancelled'})


class OrderService:
    def __init__(self, repository, notifier):
        self.repository = repository
        self.notifier = notifier

    def get_order(self, order_id):
        return self.repository.get(order_id)
