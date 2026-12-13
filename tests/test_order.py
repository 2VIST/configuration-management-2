"""Проверка порядка установки."""

import unittest

from src.order import install_order
from tests.test_graph import sample


class OrderTest(unittest.TestCase):
    """Зависимость должна располагаться перед потребителем."""

    def test_examples(self):
        """Проверить все ациклические примеры."""
        cases = dict(diamond="DBCA", chain="DCBA", filtered="DCA", single="A")
        for name, result in cases.items():
            with self.subTest(name=name):
                self.assertEqual(install_order(sample(name)), list(result))

    def test_cycle(self):
        """Объяснить невозможность строгого порядка."""
        with self.assertRaisesRegex(ValueError, "A -> B -> C -> A"):
            install_order(sample("cycle"))
