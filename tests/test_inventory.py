import unittest

from inventory import Inventory, Product


class TestInventory(unittest.TestCase):

    def setUp(self):
        self.inventory = Inventory()

        self.product = Product(
            "P001",
            "Laptop",
            "Electronics",
            10,
            50000,
            3
        )

    def test_add_product(self):
        self.inventory.add_product(self.product)

        self.assertEqual(len(self.inventory.products), 1)
        self.assertEqual(
            self.inventory.find_product("P001").name,
            "Laptop"
        )

    def test_duplicate_product_id(self):
        self.inventory.add_product(self.product)

        duplicate = Product(
            "P001",
            "Mouse",
            "Electronics",
            20,
            500,
            5
        )

        with self.assertRaises(ValueError):
            self.inventory.add_product(duplicate)

    def test_search_product(self):
        self.inventory.add_product(self.product)

        results = self.inventory.search("Laptop")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].product_id, "P001")

    def test_add_stock(self):
        self.inventory.add_product(self.product)

        self.inventory.add_stock("P001", 5)

        self.assertEqual(
            self.inventory.find_product("P001").quantity,
            15
        )

    def test_remove_stock(self):
        self.inventory.add_product(self.product)

        self.inventory.remove_stock("P001", 4)

        self.assertEqual(
            self.inventory.find_product("P001").quantity,
            6
        )

    def test_remove_more_stock_than_available(self):
        self.inventory.add_product(self.product)

        with self.assertRaises(ValueError):
            self.inventory.remove_stock("P001", 20)

    def test_low_stock(self):
        low_stock_product = Product(
            "P002",
            "Keyboard",
            "Electronics",
            2,
            1500,
            5
        )

        self.inventory.add_product(low_stock_product)

        results = self.inventory.get_low_stock_products()

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].product_id, "P002")

    def test_inventory_value(self):
        self.inventory.add_product(self.product)

        expected_value = 10 * 50000

        self.assertEqual(
            self.inventory.total_inventory_value(),
            expected_value
        )


if __name__ == "__main__":
    unittest.main()