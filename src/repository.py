"""Извлечение прямых зависимостей из ответа PyPI."""

import json
import re
from urllib.error import URLError
from urllib.request import urlopen

from src.config import NAME
from src.markers import active


def normalize(name):
    """Привести варианты написания имени к одному виду."""
    return re.sub(r"[-_.]+", "-", name.lower())


def dependencies(info):
    """Получить уникальные имена обязательных зависимостей."""
    items = info.get("requires_dist")
    if items is None:
        return []
    if not isinstance(items, list):
        raise ValueError("Некорректное поле requires_dist")
    result = []
    for item in items:
        if not isinstance(item, str):
            raise ValueError("Ожидается строка Requires-Dist")
        text, _, marker = item.partition(";")
        match = re.match(NAME, text.strip())
        if not match:
            raise ValueError(f"Некорректная зависимость: {text}")
        if active(marker):
            result.append(normalize(match.group()))
    return sorted(set(result))


def fetch(base, name):
    """Прочитать метаданные последнего выпуска по HTTP."""
    url = f"{base.rstrip('/')}/{name}/json"
    try:
        with urlopen(url, timeout=20) as response:
            data = json.load(response)
    except (URLError, OSError, ValueError) as error:
        raise ValueError(f"{name}: ошибка запроса {url} — {error}") from error
    if not isinstance(data, dict) or not isinstance(data.get("info"), dict):
        raise ValueError(f"{name}: в ответе нет объекта info")
    return dependencies(data["info"])
