import random

# Разбиение Ломуто
def partition(values, left, right, rng):
    q = rng.randint(left, right)
    values[q], values[right] = values[right], values[q]
    pivot = values[right]
    i = left
    for j in range(left, right):
        if values[j] <= pivot:
            values[i], values[j] = values[j], values[i]
            i += 1
    values[i], values[right] = values[right], values[i]
    return i

# Поиск k-й порядковой статистики
def statistic(values, k, seed=None):
    if not values:
        raise ValueError("Массив не должен быть пустым")
    if not isinstance(k, int) or isinstance(k, bool):
        raise ValueError("k должно быть целым числом")
    if not 1 <= k <= len(values):
        raise ValueError(
            "k должно быть от 1 до длины массива"
        )
    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1
    while left < right:
        p = partition(values, left, right, rng)
        if target == p:
            return values[p]
        elif target < p:
            right = p - 1
        else:
            left = p + 1
    return values[left]