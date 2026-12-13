"""Точка входа консольного приложения."""

import argparse
import sys
from pathlib import Path

from src.config import read_config
from src.repository import fetch, normalize


def run(path):
    """Показать прямые зависимости пакета."""
    config = read_config(path)
    name = normalize(config["package"])
    if config["test_mode"]:
        raise ValueError("На этапе 2 нужен URL")
    print(", ".join(fetch(config["repository"], name)) or "Нет зависимостей")


def main():
    """Запустить анализ или вывести диагностическое сообщение."""
    parser = argparse.ArgumentParser(description="Граф зависимостей")
    parser.add_argument("config", type=Path, help="конфигурация JSON")
    try:
        run(parser.parse_args().config)
    except (ValueError, OSError, RecursionError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
