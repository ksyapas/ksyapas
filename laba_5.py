import sys
from cli import main


def pokazat_spravku():
    print("mathtool — консольное математическое приложение")
    print()
    print("Использование:")
    print("python laba_5.py")
    print("python laba_5.py --help")
    print("python laba_5.py <команда> --help")
    print()

    print("Решение уравнений:")
    print("python laba_5.py solve -a 1 -b -3 -c 2")
    print()

    print("Статистические показатели:")
    print("python laba_5.py stats")
    print("python laba_5.py stats --input number.txt")
    print()

    print("Математические ряды:")
    print("python laba_5.py series --func sqplus --terms 6")
    print("python laba_5.py series --func sqplus --eps 0.0001")
    print()

    print("Вычисление интегралов:")
    print("python laba_5.py integrate --func ratio --from 0 --to 20 --steps 1000")
    print()

    print("Генерация массива:")
    print("python laba_5.py fill -c 20 --min -10 --max 10 --seed 1 -o small.txt")
    print()

    print("Сортировка массива:")
    print("python laba_5.py sort -m bubble -i small.txt")
    print("python laba_5.py sort -m counting -i small.txt -o sorted.txt")
    print("python laba_5.py sort -m quick -i small.txt --order desc")
    print()

    print("Двоичный поиск:")
    print("python laba_5.py search -v 5 -i sorted.txt")
    print()

    print("Поиск порядковой статистики:")
    print("python laba_5.py select -k 4 -i selection.txt --seed 1")
    print("python laba_5.py select -k 2")
    print()

    print("Перемешивание массива:")
    print("python laba_5.py shuffle")
    print("python laba_5.py shuffle -i selection.txt")
    print("python laba_5.py shuffle -i selection.txt --seed 1")
    print("python laba_5.py shuffle -i selection.txt --seed 1 -o shuffled.txt")
    print()

    print("Запуск модульных тестов:")
    print("python -m unittest discover -s tests -v")
    print()

    print("Ограничения:")
    print("Коэффициенты уравнения: от -10000 до 10000.")
    print("Элементы массива: целые числа от -100 до 100.")
    print("Количество элементов: от 1 до 1000000.")
    print("Номер k: от 1 до длины массива.")


if __name__ == "__main__":
    if len(sys.argv) == 1 or sys.argv[1] in ["--help", "-h"]:
        pokazat_spravku()
    else:
        main()