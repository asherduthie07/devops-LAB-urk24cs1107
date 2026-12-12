import json
import os
from pathlib import Path
import unittest

from shop import cart_total

class CartTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(Path(os.environ["LAB_CATALOG"]).read_text())

    def test_checkout_total(self):
        self.assertEqual(cart_total(self.catalog, "Notebook", 2), 240)

    def test_second_product(self):
        self.assertEqual(cart_total(self.catalog, "Pen", 3), 90)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            cart_total(self.catalog, "Notebook", 0)

    def test_unknown_item(self):
        with self.assertRaises(KeyError):
            cart_total(self.catalog, "Unknown item", 1)
