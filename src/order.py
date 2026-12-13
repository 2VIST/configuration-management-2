"""Порядок установки зависимостей."""

def install_order(graph):
    """Добавить пакет после всех его зависимостей или указать цикл."""
    result = []
    done = set()
    path = []

    def visit(name):
        """Обработать одну ветвь с проверкой текущего пути."""
        if name in done:
            return
        if name in path:
            cycle = path[path.index(name):] + [name]
            raise ValueError("Цикл: " + " -> ".join(cycle))
        path.append(name)
        for child in graph[name]:
            visit(child)
        path.pop()
        done.add(name)
        result.append(name)

    for name in graph:
        visit(name)
    return result
