"""Проверка DOT."""

import unittest

from src.render import dot
from tests.test_graph import sample


class RenderTest(unittest.TestCase):
    """Граф должен сохранять вершины и рёбра."""

    def test_isolated(self):
        """Показать даже корень без рёбер."""
        text = dot(sample("single"))
        self.assertIn('"A"', text)
        self.assertNotIn("->", text)

    def test_back_edge(self):
        """Не потерять замыкающее ребро."""
        text = dot(sample("cycle"))
        self.assertIn('"C" -> "A";', text)
        self.assertEqual(text.count("->"), 3)

    def test_empty(self):
        """После фильтрации граф может оказаться пустым."""
        text = dot({})
        self.assertTrue(text.startswith("digraph"))
        self.assertTrue(text.endswith("}"))
