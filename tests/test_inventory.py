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


if __name__ == "__main__":
    unittest.main()
