"""Точка входа консольного приложения."""

import argparse
import sys
from pathlib import Path

from src.config import read_config
from src.graph import build
from src.render import dot


def run(path):
    """Вывести описание графа в формате DOT."""
    graph = build(read_config(path), path.parent)
    print(dot(graph))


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
