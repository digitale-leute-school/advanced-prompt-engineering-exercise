import unittest
from order_service import Order, OrderRepository, NotificationOutbox, OrderService, OrderNotFoundError


class ExistingBehavior(unittest.TestCase):
    def setUp(self):
        self.outbox = NotificationOutbox()
        self.service = OrderService(OrderRepository([Order(1, 'reader@example.test')]), self.outbox)

    def test_get_existing(self):
        self.assertEqual(self.service.get_order(1).status, 'pending')

    def test_missing(self):
        with self.assertRaises(OrderNotFoundError): self.service.get_order(99)

    def test_read_does_not_notify(self):
        self.service.get_order(1)
        self.assertEqual(self.outbox.messages, [])
