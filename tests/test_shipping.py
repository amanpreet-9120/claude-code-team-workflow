import unittest

from store.orders import LineItem, Order
from store.shipping import EXPRESS, STANDARD, shipping_cost


def sample_order(method=STANDARD):
    return Order(
        order_id="A100",
        customer_id="C1",
        items=[
            LineItem("TENT-2P", "Two-person tent", 249.00, 1),
            LineItem("POLE-KIT", "Tent pole repair kit", 19.50, 2),
        ],
        shipping_method=method,
    )


class TestShippingCost(unittest.TestCase):
    def test_standard_under_threshold_costs_7_95(self):
        self.assertEqual(shipping_cost(50.00, STANDARD), 7.95)

    def test_standard_at_exactly_100_is_not_free(self):
        self.assertEqual(shipping_cost(100.00, STANDARD), 7.95)

    def test_standard_over_100_is_free(self):
        self.assertEqual(shipping_cost(100.01, STANDARD), 0.00)

    def test_express_under_threshold_costs_19_95(self):
        self.assertEqual(shipping_cost(50.00, EXPRESS), 19.95)

    def test_express_over_threshold_costs_19_95(self):
        self.assertEqual(shipping_cost(500.00, EXPRESS), 19.95)

    def test_unknown_method_raises(self):
        with self.assertRaises(ValueError):
            shipping_cost(50.00, "overnight")


class TestOrderShipping(unittest.TestCase):
    def test_default_method_is_standard_and_free_over_100(self):
        order = sample_order()
        self.assertEqual(order.shipping_method, STANDARD)
        self.assertEqual(order.shipping_cost(), 0.00)
        self.assertEqual(order.grand_total(), 288.00)

    def test_express_order_grand_total_includes_express_rate(self):
        self.assertEqual(sample_order(EXPRESS).grand_total(), 307.95)

    def test_small_order_grand_total_includes_standard_rate(self):
        order = Order(
            order_id="A101",
            customer_id="C1",
            items=[LineItem("POLE-KIT", "Tent pole repair kit", 19.50, 1)],
        )
        self.assertEqual(order.shipping_cost(), 7.95)
        self.assertEqual(order.grand_total(), 27.45)

    def test_empty_order_has_no_shipping_cost(self):
        for method in (STANDARD, EXPRESS):
            order = Order(order_id="A102", customer_id="C1", shipping_method=method)
            self.assertEqual(order.shipping_cost(), 0.00)
            self.assertEqual(order.grand_total(), 0.00)


if __name__ == "__main__":
    unittest.main()
