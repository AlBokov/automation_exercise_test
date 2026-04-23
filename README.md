## 📋 О проекте
Проект содержит набор smoke-тестов для сайта Automation Exercise — учебного интернет-магазина для тестирования.

#### Цели проекта:

✅ Проведение smoke-тестирования ключевого функционала сайта

✅ Отработка навыков автоматизации тестирования на Python с использованием Playwright и Pytest

✅ Изучение и внедрение современных инструментов для отчётности (Allure)

### 🛠 Используемые технологии
- Язык программирования - Python 3.8+	
- Автоматизация браузера - Playwright
- Фреймворк для запуска тестов - Pytest
- Генерация детальных отчётов - Allure
- Интеграция Playwright с Pytest - pytest-playwright
- Интеграция Allure с Pytest - allure-pytest

## 🚀 Настройка и запуск проекта
### 1. Клонирование репозитория
```
git clone 
cd automation_exercise_test
```
### 2. Создание и активация виртуального окружения
Windows:
```
python -m venv venv1
venv1\Scripts\activate
```

macOS / Linux:
```
python3 -m venv venv1
source venv1/bin/activate
```
### 3. Установка зависимостей

#### Обновление pip
```
python.exe -m pip install --upgrade pip
```
#### Установка всех зависимостей
```
pip install -r requirements.txt
```
#### Установка браузеров Playwright
```
playwright install
```
### 4. Запуск тестов

#### Обычный запуск всех тестов с генерацией Allure-данных
```
pytest
```

### 5. Генерация и просмотр Allure-отчёта

##### Генерация и автоматическое открытие отчёта
```
allure serve ./allure-results
```
#### Или отдельная генерация и просмотр
```
allure generate ./allure-results -o ./allure-report --clean
allure open ./allure-report
```

### 🐞 Отладка и диагностика
Генерация кода через Playwright Inspector
```
playwright codegen https://automationexercise.com
```

Трассировка (trace) для анализа падений

# Запуск с сохранением трассировки только при падении (рекомендуется для CI)
```
pytest --tracing retain-on-failure
```

# Просмотр трассировки
```
playwright show-trace trace.zip
```

### Полезные флаги Pytest


Детальный вывод
```
pytest -v
```
Остановка при первом падении
```
pytest -x
```
Запуск с определённой маркировкой
```
pytest -m smoke
```
Вывод print() в консоль
```
pytest -s
```
### 📊 Отчётность
Allure Report (основной инструмент)
Проект использует Allure для генерации наглядных и информативных отчётов.

#### Возможности Allure в проекте:

📈 Графики и диаграммы прохождения тестов

🏷 Группировка по фичам и эпикам

⏱ Время выполнения каждого теста и шага

📎 Вложения (скриншоты, логи, трассировки)

🔗 Связь с баг-трекерами

#### Пример отчёта Allure:
![alt text](image-1.png)