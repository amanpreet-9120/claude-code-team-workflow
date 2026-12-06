import unittest

from store import inventory


class TestInventory(unittest.TestCase):
    def test_out_of_stock(self):
        self.assertFalse(inventory.in_stock("STOVE-1"))

    def test_in_stock(self):
        self.assertTrue(inventory.in_stock("TENT-2P"))

    def test_reserve_rejects_more_than_in_stock(self):
        available = inventory.STOCK["TENT-2P"]["qty"]
        with self.assertRaises(ValueError):
            inventory.reserve("TENT-2P", available + 1)
        self.assertEqual(inventory.STOCK["TENT-2P"]["qty"], available)

    def test_reserve_reduces_stock(self):
        available = inventory.STOCK["TENT-2P"]["qty"]
        self.addCleanup(inventory.STOCK["TENT-2P"].__setitem__, "qty", available)
        inventory.reserve("TENT-2P", 3)
        self.assertEqual(inventory.STOCK["TENT-2P"]["qty"], available - 3)

    def test_reserve_rejects_negative_qty(self):
        available = inventory.STOCK["TENT-2P"]["qty"]
        with self.assertRaises(ValueError):
            inventory.reserve("TENT-2P", -5)
        self.assertEqual(inventory.STOCK["TENT-2P"]["qty"], available)

    def test_reserve_rejects_zero_qty(self):
        with self.assertRaises(ValueError):
            inventory.reserve("TENT-2P", 0)

    def test_reserve_unknown_sku_raises_key_error(self):
        with self.assertRaises(KeyError):
            inventory.reserve("NO-SUCH-SKU", 1)

    def test_in_stock_unknown_sku_is_false(self):
        self.assertFalse(inventory.in_stock("NO-SUCH-SKU"))


if __name__ == "__main__":
    unittest.main()
