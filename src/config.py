"""Чтение параметров из JSON."""

import json
import re
from pathlib import Path
from urllib.parse import urlsplit

NAME = r"[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?"
FIELDS = {"package", "repository", "test_mode", "filter"}


def check_source(source, test, folder):
    """Проверить URL или существование локального файла."""
    if not isinstance(source, str) or not source.strip():
        raise ValueError("repository: нужна непустая строка")
    if test:
        if not (folder / source).is_file():
            raise ValueError(f"repository: файл не найден — {source}")
        return
    check_url(source)


def check_url(source):
    """Проверить структуру адреса репозитория."""
    url = urlsplit(source)
    if url.scheme not in ("https", "http") or not url.hostname:
        raise ValueError("repository: укажите HTTP(S) URL")
    if url.query or url.fragment or re.search(r"\s", source):
        raise ValueError("repository: лишние символы в адресе")
    if url.port == 0:
        raise ValueError("repository: неверный порт")


def read_config(path):
    """Вернуть проверенные параметры без подстановки значений."""
    path = Path(path)
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError("Ожидается объект JSON")
    if set(data) != FIELDS:
        fields = sorted(FIELDS.symmetric_difference(data))
        raise ValueError("Проверьте поля: " + ", ".join(fields))
    test = data["test_mode"]
    if not isinstance(test, bool):
        raise ValueError("test_mode: допустимы true или false")
    name = data["package"]
    pattern = "[A-Z]+" if test else NAME
    if not isinstance(name, str) or not re.fullmatch(pattern, name):
        raise ValueError("package: недопустимое имя пакета")
    if not isinstance(data["filter"], str):
        raise ValueError("filter: ожидается строка")
    check_source(data["repository"], test, path.parent)
    return data
