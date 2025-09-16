
"""
Найти максимальный M такой, что для всех n в [-M, M]:
    id(a) == id(b)
"""

def is_cached(n):
    # создаём два объекта int для одного значения n в рантайме для избежания компиляторных оптимизаций
    a = int(str(n))
    b = int(str(n))
    return id(a) == id(b)

def find_cache_bounds(search_limit):
    # поиск максимального положительного числа
    n = 0
    while n <= search_limit and is_cached(n):
        n += 1
    max_pos = n - 1

    # отрицателього
    n = 0
    while n <= search_limit and is_cached(-n):
        n += 1
    max_neg = n - 1

    # М - максимальное симметричное
    M = min(max_pos, max_neg)
    return M, max_neg, max_pos

if __name__ == "__main__":
    M, max_neg, max_pos = find_cache_bounds(search_limit=20000)
    print(f"Максимальное положительное кэшируемое значение (>=0): {max_pos}")
    print(f"Максимальное отрицательное кэшируемое значение (<=0): -{max_neg}")
    print(f"Максимальный диапазон целых чисел [-M, M]: M = {M}")

