### Цель проекта. 
Проведение smok тестов для сайта https://automationexercise.com 
#### Дополнительная цель: 
Отработка навыков автотестирования с использованием языка python и библиотек playwright и pytest

### Настройка и запуск проекта

1. Устновка вирутального окружения 
```
python -m venv
```

2. Запуск виртуального окуржения 
```
venv1\Scripts\activate
```

3. Установка зависимостей
```
python.exe -m pip install --upgrade pip
pip install -r requirements.txt
```

4. Для запуска тестов 
```
pytest 
```

5. Отладка по коду
``` 
playwright codegen
```

6. Включить трассировку только при падении тестов (рекомендуется для CI)
```
pytest --tracing retain-on-failure
```

7. Команда для запуска файла trace.zip
```
playwright show-trace .\trace.zip
```

### Отчетность. 
Для отчености испольуетс библиотке pytest-html

#### Пример отчетности 
![alt text](image.png)