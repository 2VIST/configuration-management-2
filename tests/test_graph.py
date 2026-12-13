"""Проверки тестовых графов."""

import unittest
from pathlib import Path

from src.config import read_config
from src.graph import bfs, build


def sample(name):
    """Построить граф примера."""
    path = Path("configs") / f"{name}.json"
    return build(read_config(path), path.parent)


class GraphTest(unittest.TestCase):
    """Обход в ширину, циклы и фильтрация."""

    def test_levels(self):
        """Сначала обойти соседей, затем их зависимости."""
        calls = []
        data = sample("diamond")

        def load(name):
            """Запомнить каждый запрос."""
            calls.append(name)
            return data[name]

        graph = bfs("A", load)
        self.assertEqual(calls, list("ABCD"))
        self.assertEqual(graph["C"], ["D"])
        self.assertNotIn("X", graph)

    def test_cycle(self):
        """Сохранить обратное ребро."""
        self.assertEqual(sample("cycle")["C"], ["A"])

    def test_filter(self):
        """Общая вершина остаётся достижимой через C."""
        self.assertEqual(list(sample("filtered")), list("ACD"))
        self.assertEqual(bfs("ABC", lambda _: [], "bc"), {})

    def test_single(self):
        """Изолированный корень присутствует в графе."""
        self.assertEqual(sample("single"), {"A": []})

    def test_self(self):
        """Петля не приводит к повторной обработке."""
        self.assertEqual(bfs("A", lambda _: ["A", "A"]), {"A": ["A"]})
