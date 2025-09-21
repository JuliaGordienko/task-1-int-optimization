## Проект task-2-bignum-arithmetic

Требуется Python 3.12 или выше.

# Установка и запуск
### Установка (Linux / macOS)
python3 -m venv .venv\
source .venv/bin/activate\

### Установка (Windows Powershell)
python -m venv .venv\
.venv\Scripts\Activate.ps1\

### Зaпycк
python main.py

# Задание

Известно, что в современной реализации CPython следующий код x = 5 y = 5 дает две ссылки х и у на один и тот же объект int (5), то есть id(x) == id(y).
Задача Найти максимальный диапазон целых чисел [-М, М], для которого вышеобозначенное утверждение верно.
