import unittest

from store import inventory


class TestInventory(unittest.TestCase):
    def test_out_of_stock(self):
        self.assertFalse(inventory.in_stock("STOVE-1"))

    def test_in_stock(self):
        self.assertTrue(inventory.in_stock("TENT-2P"))


if __name__ == "__main__":
    unittest.main()
