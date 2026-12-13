"""Проверка условий Requires-Dist без исполнения кода из метаданных."""

import ast
import operator
import os
import platform
import sys

ENV = {
    "extra": "",
    "python_version": f"{sys.version_info.major}.{sys.version_info.minor}",
    "python_full_version": platform.python_version(),
    "sys_platform": sys.platform,
    "platform_system": platform.system(),
    "platform_machine": platform.machine(),
    "implementation_name": sys.implementation.name,
    "platform_python_implementation": platform.python_implementation(),
    "os_name": os.name,
}
OPS = {
    ast.Eq: operator.eq, ast.NotEq: operator.ne, ast.Lt: operator.lt,
    ast.LtE: operator.le, ast.Gt: operator.gt, ast.GtE: operator.ge,
}


def value(node):
    """Получить строковую константу или значение известного поля."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.Name) and node.id in ENV:
        return ENV[node.id]
    raise ValueError("Неизвестный параметр в условии зависимости")


def compare(node):
    """Сравнить строки или числовые компоненты версии Python."""
    left = value(node.left)
    right = value(node.comparators[0])
    op = type(node.ops[0])
    if op is ast.In:
        return left in right
    if op is ast.NotIn:
        return left not in right
    if op not in OPS:
        raise ValueError("Неизвестная операция сравнения")
    names = {getattr(x, "id", "") for x in (node.left, node.comparators[0])}
    if names & {"python_version", "python_full_version"}:
        left = tuple(map(int, left.split(".")))
        right = tuple(map(int, right.split(".")))
    return OPS[op](left, right)


def check(node):
    """Разрешить только сравнения и логические связки."""
    if isinstance(node, ast.BoolOp):
        combine = all if isinstance(node.op, ast.And) else any
        return combine(check(part) for part in node.values)
    if isinstance(node, ast.Compare) and len(node.ops) == 1:
        return compare(node)
    raise ValueError("Неподдерживаемое условие зависимости")


def active(marker):
    """Проверить маркер для текущей системы без дополнительных опций."""
    if not marker:
        return True
    try:
        return check(ast.parse(marker.strip(), mode="eval").body)
    except SyntaxError as error:
        raise ValueError(f"Не удалось разобрать условие: {marker}") from error
