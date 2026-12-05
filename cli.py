
import argparse
import sys
import time

from calc import equation
from calc import stats
from calc import series
from calc import integrate

from calc.arrays import MIN_VALUE, MAX_VALUE, MAX_COUNT
from calc.arrays import binary_search, generate_array
from calc.sorting import METHODS

from calc.arrays import shuffle
from calc.selection import statistic


def read_array(path=None):
    """Читает массив целых чисел из файла или с клавиатуры"""
    if path:
        with open(path, encoding="utf-8-sig") as file:
            text = file.read()
    else:
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break

            if not line.strip():
                break

            lines.append(line)

        text = " ".join(lines)

    text = text.replace(",", " ")
    words = text.split()

    numbers = []
    for word in words:
        numbers.append(int(word))

    if not 1 <= len(numbers) <= MAX_COUNT:
        raise ValueError("Количество элементов вне диапазона 1..1000000")

    for number in numbers:
        if not MIN_VALUE <= number <= MAX_VALUE:
            raise ValueError("Число вне диапазона -100..100")

    return numbers


def write_array(values, path, title="Сгенерированный массив"):
    """Записывает массив целых чисел в файл"""
    if path is None:
        print(title + ":")
        print(" ".join(map(str, values)))
    else:
        with open(path, "w", encoding="utf-8") as file:
            file.write(" ".join(map(str, values)) + "\n")


def fill_array(count, low, high, seed, output_path):
    """Создает случайный массив и записывает его в файл"""
    try:
        numbers = generate_array(count, low, high, seed)
        write_array(numbers, output_path)

    except (ValueError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

    return 0


def sort_array(input_path, output_path, method,
               descending=False, show_time=False):
    """Читает массив, сортирует его и записывает результат"""
    try:
        numbers = read_array(input_path)
        sorting_function = METHODS[method]

        if show_time:
            start_time = time.perf_counter()

            sorting_function(numbers, descending)

            end_time = time.perf_counter()

            elapsed_time = end_time - start_time
            print(
                f"Время сортировки {method}: "
                f"{elapsed_time:.6f} секунд"
            )
        else:
            sorting_function(numbers, descending)

        #write_array(
        #    numbers,
         #   output_path,
          #  "Отсортированный массив"
       # )

    except (ValueError, OSError, KeyError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

    return 0


def search_array(input_path, target, show_index=False):
    """Ищет число в массиве"""
    try:
        numbers = read_array(input_path)

        index = binary_search(numbers, target)

        if index is not None:
            if show_index:
                return index + 1

            return numbers[index]

        return None

    except (ValueError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        raise SystemExit(1)

# Обработка поиска порядковой статистики
def select_array(input_path, k, seed=None):
    try:
        numbers = read_array(input_path)

        result = statistic(numbers, k, seed)

        print("Значение порядковой статистики:", result)

    except (ValueError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

    return 0


# Обработка перемешивания массива
def shuffle_array(input_path, output_path, seed=None):
    try:
        numbers = read_array(input_path)
        shuffle(numbers, seed)
        if output_path is None:
            print("Перемешанный массив:")
            print(*numbers)
        else:
            write_array(numbers, output_path)
            print(f"Записано {len(numbers)} элементов в файл {output_path}")
        print("Массив перемешан.")
    except (ValueError, OSError) as error:
        print("Ошибка:", error, file=sys.stderr)
        return 1
    return 0

def main():
    parser = argparse.ArgumentParser(
        description="Программа для решения уравнений, обработки чисел, рядов и интегралов"
    )

    subparsers = parser.add_subparsers(dest="command")

    # Команда solve
    solve_parser = subparsers.add_parser(
        "solve",
        help="Решение квадратного или линейного уравнения"
    )
    solve_parser.add_argument("-a", type=int, required=True)
    solve_parser.add_argument("-b", type=int, required=True)
    solve_parser.add_argument("-c", type=int, required=True)

    # Команда stats
    stats_parser = subparsers.add_parser("stats")
    stats_parser.add_argument("--input", type=str)

    # Команда series
    series_parser = subparsers.add_parser("series")
    series_parser.add_argument(
        "--func",
        choices=sorted(series.FORMULAS),
        required=True
    )

    group = series_parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--terms", type=int)
    group.add_argument("--eps", type=float)

    # Команда integrate
    integrate_parser = subparsers.add_parser("integrate")
    integrate_parser.add_argument(
        "--func",
        choices=sorted(integrate.FORMULAS),
        required=True
    )
    integrate_parser.add_argument(
        "--from",
        dest="start",
        type=float,
        required=True
    )
    integrate_parser.add_argument(
        "--to",
        dest="end",
        type=float,
        required=True
    )
    integrate_parser.add_argument(
        "--steps",
        type=int,
        required=True
    )

    # Команда fill
    fill_parser = subparsers.add_parser("fill")
    fill_parser.add_argument("-c", "--count", type=int)
    fill_parser.add_argument(
        "--min",
        dest="low",
        type=int,
        default=-100
    )
    fill_parser.add_argument(
        "--max",
        dest="high",
        type=int,
        default=100
    )
    fill_parser.add_argument("--seed", type=int)
    fill_parser.add_argument("-o", "--output", type=str)

    # Команда sort
    sort_parser = subparsers.add_parser("sort")
    sort_parser.add_argument("-i", "--input")
    sort_parser.add_argument("-o", "--output")
    sort_parser.add_argument(
        "-m",
        "--method",
        choices=sorted(METHODS),
        required=True
    )
    sort_parser.add_argument(
        "--order",
        choices=["asc", "desc"],
        default="asc"
    )
    sort_parser.add_argument(
        "--time",
        action="store_true",
        help="Показать время сортировки"
    )

    # Команда search
    search_parser = subparsers.add_parser("search")
    search_parser.add_argument(
        "-i",
        "--input",
        type=str,
        required=True
    )
    search_parser.add_argument(
        "-v",
        "--target",
        type=int,
        required=True
    )
    search_parser.add_argument(
        "--index",
        action="store_true",
        help="Показать позицию найденного числа"
    )

        # Команда select
    select_parser = subparsers.add_parser("select")
    select_parser.add_argument(
        "-k",
        "--rank",
        type=int,
        required=True
    )
    select_parser.add_argument(
        "-i",
        "--input",
        type=str
    )
    select_parser.add_argument(
        "--seed",
        type=int
    )
    # Команда shuffle
    shuffle_parser = subparsers.add_parser("shuffle")
    shuffle_parser.add_argument(
        "-i",
        "--input",
        type=str
    )
    shuffle_parser.add_argument(
        "--seed",
        type=int
    )
    shuffle_parser.add_argument(
        "-o",
        "--output",
        type=str
    )

    args = parser.parse_args()

    # Обработка команды fill
    if args.command == "fill":
        exit_code = fill_array(
            args.count,
            args.low,
            args.high,
            args.seed,
            args.output
        )
        raise SystemExit(exit_code)

    # Обработка команды sort
    elif args.command == "sort":
        exit_code = sort_array(
            args.input,
            args.output,
            args.method,
            args.order == "desc",
            args.time
        )
        raise SystemExit(exit_code)

        # Обработка команды select
    elif args.command == "select":
        exit_code = select_array(
            args.input,
            args.rank,
            args.seed
        )
        raise SystemExit(exit_code)
    
    # Обработка команды shuffle
    elif args.command == "shuffle":
        exit_code = shuffle_array(
            args.input,
            args.output,
            args.seed
        )
        raise SystemExit(exit_code)

    # Обработка команды search
    elif args.command == "search":
        result = search_array(
            args.input,
            args.target,
            args.index
        )

        if result is None:
            print("Число не найдено")
            raise SystemExit(1)

        if args.index:
            print("Позиция числа:", result)
        else:
            print("Найденное число:", result)

    # Обработка команды solve
    elif args.command == "solve":
        try:
            result = equation.solve_equation(
                args.a,
                args.b,
                args.c
            )

            print("Тип уравнения:", result["Тип уравнения"])

            if result["Дискриминант"] is not None:
                print("Дискриминант:", result["Дискриминант"])

            if len(result["Корни"]) == 0:
                print("Уравнение не имеет действительных корней")
            else:
                for i, root in enumerate(result["Корни"], start=1):
                    print(f"Корень x{i} = {root:.3f}")

        except ValueError as error:
            print("Ошибка:", error)

    # Обработка команды stats
    elif args.command == "stats":
        try:
            if args.input:
                with open(args.input, "r", encoding="utf-8") as source:
                    numbers = stats.read_numbers(source)
            else:
                numbers = []

                while True:
                    line = input()

                    if line == "":
                        break

                    for i in line.split():
                        numbers.append(int(i))

            print_statistics = stats.calculate_all(numbers)

            for name, value, form in print_statistics:
                if isinstance(value, str):
                    print(f"{name}: НЕ СУЩЕСТВУЕТ")
                else:
                    print(f"{name}: {value:{form}}")

        except ValueError as error:
            print("Ошибка:", error)

    # Обработка команды series
    elif args.command == "series":
        try:
            term, formula = series.FORMULAS[args.func]

            print("Ряд:", args.func)
            print("Формула:", formula)

            if args.terms is not None:
                result = series.calculate_sum(term, args.terms)
            else:
                result, n = series.calculate_sum_eps(term, args.eps)

            print(f"Сумма: {result:.{series.DIGITS}f}")

        except ValueError as error:
            print("Ошибка:", error)
            raise SystemExit(1)

    # Обработка команды integrate
    elif args.command == "integrate":
        try:
            function, formula, low, high, strict = (
                integrate.FORMULAS[args.func]
            )

            integrate.check_limits(
                args.start,
                args.end,
                low,
                high,
                strict
            )

            result = integrate.calculate_integral(
                function,
                args.start,
                args.end,
                args.steps
            )

            print("Функция:", args.func)
            print("Формула:", formula)
            print(f"Интеграл: {result:.{integrate.DIGITS}f}")

        except ValueError as error:
            print("Ошибка:", error)
            raise SystemExit(1)


if __name__ == "__main__":
    main()