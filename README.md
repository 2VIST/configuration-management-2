# Конфигурационное управление. Практическая работа № 2

**Студент** — Бирюков Алексей Сергеевич  
**Группа** — ИКБО-70-25  
**Вариант** — № 2

## Граф зависимостей пакетов Python

Программа строит граф прямых и транзитивных зависимостей. Стрелка A → B
означает, что пакету A необходим B. На заключительном этапе в стандартный
поток вывода записывается только текст Graphviz DOT.

**Быстрая проверка без интернета** — `python -m src.main configs/diamond.json`.
В выводе должны быть четыре ребра A → B, A → C, B → D и C → D.

## Запуск и проверка

Python 3.10 или новее. Используется стандартная библиотека.
Сборка не требуется. Все команды выполняются из корня проекта.

- Windows PowerShell — `.\run.bat configs/requests.json`
- Linux и macOS — `sh run.sh configs/requests.json`
- Проверка синтаксиса — `python -m compileall -q src tests`
- Тесты — `python -m unittest discover -s tests -v`

В Linux вместо python можно указать python3.

## Конфигурация

Все четыре поля обязательны. Пример файла configs/requests.json

```json
{
  "package": "requests",
  "repository": "https://pypi.org/pypi",
  "test_mode": false,
  "filter": ""
}
```

| Поле | Назначение | Пример ошибки |
|---|---|---|
| package | Имя пакета, в тестах заглавные латинские буквы | "?" |
| repository | Базовый URL API или путь относительно файла конфигурации | "url" в сетевом режиме |
| test_mode | true для файла, false для сети | 1 |
| filter | Исключаемая подстрока. Пустая строка отключает фильтр | 4 |

На этапе 1 программа печатает пары ключ-значение. Проверка всех четырёх
ошибок выполняется в tests/test_config.py. При ошибке код завершения равен 1.

На этапе 2 программа запрашивает /pypi/имя/json и печатает прямые
зависимости из info.requires_dist. Дополнительные группы не включаются.

На этапе 3 программа печатает списки смежности в порядке BFS.
В тестовом файле каждому имени соответствует список прямых зависимостей.
Листу соответствует пустой список. Каждый упомянутый узел должен иметь ключ.
Для запуска без сети подставьте один из следующих файлов вместо requests.json.

| Конфигурация в configs/ | Ожидаемый результат |
|---|---|
| diamond.json | A → B, C. Обе ветви ведут к D. Вершина X недостижима |
| filtered.json | Фильтр B оставляет A → C → D |
| chain.json | Цепочка A → B → C → D |
| cycle.json | Цикл A → B → C → A |
| single.json | Только вершина A |

Рекурсивная функция level обрабатывает целый уровень за вызов.
Множество seen исключает повторные запросы. Все рёбра остаются в графе.
Фильтр работает без учёта регистра. При совпадении с корнем граф пуст.

## Порядок установки на этапе 4

После построения графа функция install_order обходит ветви в глубину.
Вершина попадает в результат после зависимостей. Для diamond получается
D → B → C → A, для filtered — D → C → A, для chain — D → C → B → A.
При цикле A → B → C → A строгого порядка нет. Программа сообщает путь цикла.

Сравнение с pip приведено в [таблице результатов](comparison.md).

## Этап 5. Визуализация

Программа выводит DOT без установки Graphviz. Для преобразования в SVG
нужна команда dot из [Graphviz](https://graphviz.org/download/).
Пример из корня проекта в Windows PowerShell

```powershell
.\run.bat configs/diamond.json | dot -Tsvg -o diamond.svg
.\run.bat configs/flask.json | dot -Tsvg -o flask.svg
```

В Linux и macOS

```sh
sh run.sh configs/diamond.json | dot -Tsvg -o diamond.svg
sh run.sh configs/flask.json | dot -Tsvg -o flask.svg
```

### requests

[Исходный DOT](diagrams/requests.dot) · [Конфигурация](configs/requests.json)

![Четыре прямые зависимости requests](diagrams/requests.svg)

### Jinja2

[Исходный DOT](diagrams/jinja2.dot) · [Конфигурация](configs/jinja2.json)

![Зависимость Jinja2 от MarkupSafe](diagrams/jinja2.svg)

### Flask

[Исходный DOT](diagrams/flask.dot) · [Конфигурация](configs/flask.json)

![Общая зависимость MarkupSafe в графе Flask](diagrams/flask.svg)

## Функции и ограничения

- src/main.py — main принимает путь к JSON, run запускает анализ и выводит DOT.
- src/config.py — read_config проверяет поля, check_source и check_url проверяют источник.
- src/repository.py — fetch выполняет запрос, dependencies извлекает имена,
  normalize заменяет группы точек, дефисов и подчёркиваний одним дефисом.
- src/markers.py — active разбирает маркер, check обрабатывает and и or,
  value и compare читают и сравнивают значения. Код из метаданных не выполняется.
- src/graph.py — read_graph проверяет тестовый файл, build выбирает источник,
  bfs и level обходят граф по уровням.
- src/order.py — install_order и visit определяют порядок установки на этапе 4.
- src/render.py — dot формирует описание графа с выделенным корнем.

При сетевом запуске анализируется последний выпуск каждого пакета.
Программа не решает конфликты версий и не устанавливает пакеты. Поддержаны
обычные сравнения строк и числовых версий Python, in, not in, and и or.
Полная грамматика PEP 508 и активация extras не реализованы. При неизвестном
условии программа сообщает об ошибке. Глубина обхода ограничена рекурсией Python.

## Воспроизведение этапов

Теги stage1–stage5 соответствуют пяти этапам. Чтобы проверить, например,
вывод порядка установки, можно открыть stage4 в отдельной рабочей папке.

```sh
git worktree add --detach ../pr2-order stage4
cd ../pr2-order
python -m src.main configs/diamond.json
python -m src.main configs/cycle.json
```
