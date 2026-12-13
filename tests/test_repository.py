"""Разбор ответов без обращения к сети."""

import io
import unittest
from unittest.mock import patch

from src.repository import dependencies, fetch


class RepositoryTest(unittest.TestCase):
    """Проверка HTTP и имён пакетов."""

    def test_requirements(self):
        """Отбросить дополнения и повторяющиеся имена."""
        rows = ["Some_Name>=1", "some.name", "b[x]", 'c; extra == "dev"',
                'd; python_version < "3.9"', 'f; python_version >= "3.10"']
        info = {"requires_dist": rows}
        self.assertEqual(dependencies(info), ["b", "f", "some-name"])

    def test_empty(self):
        """Обработать отсутствие зависимостей."""
        self.assertEqual(dependencies({"requires_dist": None}), [])

    def test_http(self):
        """Проверить составление URL."""
        body = io.BytesIO(b'{"info":{"requires_dist":["A"]}}')
        with patch("src.repository.urlopen", return_value=body) as request:
            self.assertEqual(fetch("https://test/pypi/", "x"), ["a"])
            request.assert_called_once_with("https://test/pypi/x/json",
                                            timeout=20)

    def test_bad_marker(self):
        """Произвольные выражения отклоняются."""
        with self.assertRaises(ValueError):
            dependencies({"requires_dist": ["x; call()"]})
