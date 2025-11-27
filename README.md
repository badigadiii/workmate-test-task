# Настройка проекта
Создание виртуального окружения
```bash
python -m venv .venv
```
Для Windows
```
.\.venv\Scripts\activate
```
или для Linux/MacOS
```bash
. .venv/bin/activate
```

После создания виртуального окружения
```bash
pip install uv
uv sync
```

# Пример запуска
```bash
python .\main.py --files .\tests\tests_input\employees1.csv .\tests\tests_input\employees2.csv --report performance
```
или
```bash
uv run .\main.py --files .\tests\tests_input\employees1.csv .\tests\tests_input\employees2.csv --report performance
```

# Запуск тестов
```bash
uv run pytest
```