"""Чтение тестовой модели и рекурсивный обход по уровням."""

import json
import re
from functools import partial

from src.repository import fetch, normalize


def read_graph(path):
    """Проверить список смежности и замкнутость ссылок."""
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError("Ожидается объект со списками смежности")
    for name, items in data.items():
        if not re.fullmatch("[A-Z]+", name):
            raise ValueError(f"{name}: нужны заглавные латинские буквы")
        if not isinstance(items, list):
            raise ValueError(f"{name}: ожидается список зависимостей")
        for child in items:
            if not isinstance(child, str) or child not in data:
                raise ValueError(f"{name}: неизвестная зависимость {child}")
    return data


def bfs(root, load, exclude=""):
    """Рекурсивный BFS. Один вызов обрабатывает один уровень."""
    graph = {}
    seen = {root}
    pattern = exclude.casefold()

    def level(nodes):
        """Сохранить рёбра и собрать следующий уровень без повторов."""
        following = []
        for name in nodes:
            graph[name] = []
            for child in dict.fromkeys(load(name)):
                if pattern and pattern in child.casefold():
                    continue
                graph[name].append(child)
                if child not in seen:
                    seen.add(child)
                    following.append(child)
        if following:
            level(following)

    if not pattern or pattern not in root.casefold():
        level([root])
    return graph


def build(config, folder):
    """Выбрать источник и построить достижимую часть графа."""
    name = config["package"]
    source = config["repository"]
    if config["test_mode"]:
        data = read_graph(folder / source)
        if name not in data:
            raise ValueError(f"В тестовом графе нет пакета {name}")
        return bfs(name, data.__getitem__, config["filter"])
    load = partial(fetch, source)
    return bfs(normalize(name), load, normalize(config["filter"]))
