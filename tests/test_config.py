"""Ошибки настройки программы."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.config import read_config


class ConfigTest(unittest.TestCase):
    """Каждый параметр проверяется отдельно."""

    def test_bad_values(self):
        """Изменять по одному полю в рабочей конфигурации."""
        data = read_config("configs/requests.json")
        invalid = dict(package="?", repository="url", test_mode=1, filter=4)
        with TemporaryDirectory() as temp:
            path = Path(temp) / "config.json"
            for field, value in invalid.items():
                with self.subTest(field=field):
                    path.write_text(json.dumps(data | {field: value}))
                    with self.assertRaisesRegex(ValueError, field):
                        read_config(path)

    def test_missing(self):
        """Отсутствующий файл должен быть обнаружен."""
        with self.assertRaises(FileNotFoundError):
            read_config("missing.json")
