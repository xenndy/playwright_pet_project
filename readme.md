UI E2E автотесты на Python + Playwright + pytest.

### Требования

* Python 3.10–3.12


### Поднимаем проект

```bash
# 0) Клонируем репозиторий
git clone https://github.com/xenndy/playwright_pet_project.git

# 1) Виртуальное окружение
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Установка зависимостей
pip install -U pip
pip install -r requirements.txt

# 3) Установка браузеров Playwright
playwright install           # Linux: playwright install --with-deps



### Запуск тестов

```bash
# Обычный запуск всего без вывода
pytest 

# С выводом
pytest -sv

# По маркеру
pytest -m find_book

```

#  Дополнительные настройки

- HEADLESS контролируется переменной окружения `HEADLESS` (по умолчанию true); для видимого окна передай `HEADLESS=0` или `HEADLESS=false`.
- Traces при падении тестов сохраняются автоматически.

##  Просмотр traces

После запуска с включённым трейсом открыть файл трейса:
```bash
playwright show-trace traces/{trace_name}.zip
```
