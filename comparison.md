# Сравнение с pip

Проверка выполнена в Linux, Python 3.12, pip 26.2.2. Каждый пакет устанавливался
отдельно в пустую папку. Для сравнения взята строка Installing collected packages.
Имена приведены к нижнему регистру, символы подчёркивания заменены дефисом.

| Корневой пакет | Программа | pip |
|---|---|---|
| requests 2.34.2 | certifi, charset-normalizer, idna, urllib3, requests | urllib3, idna, charset-normalizer, certifi, requests |
| Jinja2 3.1.6 | markupsafe, jinja2 | markupsafe, jinja2 |
| Flask 3.1.3 | blinker, click, itsdangerous, markupsafe, jinja2, werkzeug, flask | markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, flask |

В каждом столбце зависимость появляется раньше пакета, которому она нужна.
У requests четыре независимые зависимости, поэтому их можно переставлять.
У Flask пакет MarkupSafe должен предшествовать Jinja2 и Werkzeug.
Порядок между Jinja2 и Werkzeug свободный. В программе соседи обходятся
в алфавитном порядке имён PyPI, и первый завершённый обход определяет
место пакета. В случае Jinja2 возможен только один порядок.

Пример отдельной контрольной установки в новую папку

```sh
python -m pip install --only-binary=:all: --ignore-installed --target check_flask Flask==3.1.3
```

Эти команды служат только для проверки. Программа получает данные через
urllib.request и самостоятельно разбирает JSON.
