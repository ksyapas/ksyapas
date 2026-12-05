# ksyapas

## Лабораторная работа № 5

Поиск, перемешивание и модульные тесты.

Реализованы:
- Разбиение Ломуто.
- Поиск порядковой статистики Quickselect.
- Перемешивание Фишера — Йетса.
- Модульные тесты unittest.

### Поиск порядковой статистики

`python laba_5.py select -k 4 -i selection.txt --seed 1`

### Перемешивание массива

`python laba_5.py shuffle -i selection.txt --seed 1 -o shuffled.txt`

### Запуск всех модульных тестов

`python -m unittest discover -s tests -v`