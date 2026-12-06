import unittest

from store.orders import LineItem, Order, apply_discount, refund


def sample_order():
    return Order(
        order_id="A100",
        customer_id="C1",
        items=[
            LineItem("TENT-2P", "Two-person tent", 249.00, 1),
            LineItem("POLE-KIT", "Tent pole repair kit", 19.50, 2),
        ],
    )


class TestOrders(unittest.TestCase):
    def test_total_uses_quantity(self):
        self.assertEqual(sample_order().total(), 288.00)

    def test_discount(self):
        self.assertEqual(apply_discount(sample_order(), 10), 259.20)

    def test_refund_too_large(self):
        with self.assertRaises(ValueError):
            refund(sample_order(), 1000)


if __name__ == "__main__":
    unittest.main()
