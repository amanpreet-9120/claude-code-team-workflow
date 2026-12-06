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

    def test_refund_full_amount_marks_refunded(self):
        order = sample_order()
        message = refund(order, 288.00)
        self.assertEqual(message, "Refunded $288.00 on order A100")
        self.assertEqual(order.status, "refunded")
        self.assertEqual(order.refunded_amount, 288.00)

    def test_refund_partial_marks_partially_refunded(self):
        order = sample_order()
        refund(order, 50.00)
        self.assertEqual(order.status, "partially_refunded")
        self.assertEqual(order.refunded_amount, 50.00)

    def test_refund_partials_adding_up_to_total_marks_refunded(self):
        order = sample_order()
        refund(order, 88.00)
        refund(order, 200.00)
        self.assertEqual(order.status, "refunded")

    def test_refund_rejects_repeat_refund_beyond_total(self):
        order = sample_order()
        refund(order, 200.00)
        with self.assertRaises(ValueError):
            refund(order, 200.00)
        self.assertEqual(order.refunded_amount, 200.00)

    def test_refund_rejects_any_refund_on_fully_refunded_order(self):
        order = sample_order()
        refund(order, 288.00)
        with self.assertRaises(ValueError):
            refund(order, 0.01)

    def test_refund_rejects_zero_amount(self):
        with self.assertRaises(ValueError):
            refund(sample_order(), 0)

    def test_refund_rejects_negative_amount(self):
        with self.assertRaises(ValueError):
            refund(sample_order(), -10)

    def test_refund_rounds_amount_to_cents(self):
        order = sample_order()
        refund(order, 10.004)
        self.assertEqual(order.refunded_amount, 10.00)

    def test_refund_rejects_amount_that_rounds_to_zero(self):
        with self.assertRaises(ValueError):
            refund(sample_order(), 0.004)

    def test_refund_rejects_nan(self):
        order = sample_order()
        with self.assertRaises(ValueError):
            refund(order, float("nan"))
        self.assertEqual(order.refunded_amount, 0.00)
        self.assertEqual(order.status, "open")

    def test_refund_rejects_infinity(self):
        with self.assertRaises(ValueError):
            refund(sample_order(), float("inf"))

    def test_refund_rejects_negative_infinity(self):
        with self.assertRaises(ValueError):
            refund(sample_order(), float("-inf"))

    def test_discount_rejects_nan(self):
        with self.assertRaises(ValueError):
            apply_discount(sample_order(), float("nan"))

    def test_discount_rejects_infinity(self):
        with self.assertRaises(ValueError):
            apply_discount(sample_order(), float("inf"))

    def test_discount_rejects_negative_infinity(self):
        with self.assertRaises(ValueError):
            apply_discount(sample_order(), float("-inf"))

    def test_discount_rejects_below_zero(self):
        with self.assertRaises(ValueError):
            apply_discount(sample_order(), -1)

    def test_discount_rejects_above_100(self):
        with self.assertRaises(ValueError):
            apply_discount(sample_order(), 101)

    def test_discount_of_zero_keeps_total(self):
        self.assertEqual(apply_discount(sample_order(), 0), 288.00)

    def test_discount_of_100_is_free(self):
        self.assertEqual(apply_discount(sample_order(), 100), 0.00)


if __name__ == "__main__":
    unittest.main()
