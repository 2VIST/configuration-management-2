"""Представление графа на языке DOT."""

import json


def dot(graph):
    """Сформировать ориентированный граф, включая изолированные узлы."""
    rows = [
        "digraph dependencies {",
        '  graph [rankdir=LR, bgcolor="#ffffff", pad=0.25];',
        '  node [shape=box, style="rounded,filled", fontname="Arial",',
        '        color="#9abac9", fillcolor="#eef6fa", fontcolor="#153448"];',
        '  edge [color="#45778e", arrowsize=0.75];',
    ]
    root = next(iter(graph), None)
    accent = ' [fillcolor="#135468", fontcolor="white"]'
    for name in graph:
        style = accent if name == root else ""
        rows.append(f"  {json.dumps(name)}{style};")
    for name, items in graph.items():
        for child in items:
            rows.append(f"  {json.dumps(name)} -> {json.dumps(child)};")
    rows.append("}")
    return "\n".join(rows)
