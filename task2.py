import time
import itertools
import matplotlib.pyplot as plt


# 1. ПОЛНЫЙ ПЕРЕБОР  — сложность O(2^n)
def brute_force(capacity, items):
    # items = [(название, вес, ценность), ...]
    n = len(items)
    best_value = 0
    best_set = []
    # перебираю все 2^n подмножеств через битовую маску
    for mask in range(1 << n):
        w_sum = 0
        v_sum = 0
        current = []
        for i in range(n):
            if mask & (1 << i):           # если i-й бит = 1 — предмет взят
                name, w, v = items[i]
                w_sum += w
                v_sum += v
                current.append(name)
        if w_sum <= capacity and v_sum > best_value:   # если набор влезает и он ценнее текущего рекорда — запоминаю его
            best_value = v_sum
            best_set = current
    return best_set, best_value


# 2. ЖАДНЫЙ АЛГОРИТМ — сложность O(n log n)

def greedy(capacity, items):
    # Сортирую по удельной ценности (ценность / вес), по убыванию
    sorted_items = sorted(items, key=lambda x: x[2] / x[1], reverse=True)
    best_value = 0
    best_set = []
    free = capacity
    for name, w, v in sorted_items:
        if w <= free:                     # если предмет ещё влезает — беру
            best_set.append(name)
            best_value += v
            free -= w
    return best_set, best_value


# 3. ДИНАМИЧЕСКОЕ ПРОГРАММИРОВАНИЕ — сложность O(n * W)
def knapsack_dp(capacity, items):
    n = len(items)
    # dp[i][w] — макс. ценность из первых i предметов при вместимости w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name, weight, value = items[i - 1]
        for w in range(capacity + 1):
            if weight <= w:
                dp[i][w] = max(dp[i - 1][w],
                               dp[i - 1][w - weight] + value)
            else:
                dp[i][w] = dp[i - 1][w]

    # обратный ход — восстанавливаю набор
    chosen = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            name, weight, value = items[i - 1]
            chosen.append(name)
            w -= weight
    chosen.reverse()
    return chosen, dp[n][capacity]

# замер времени и построение графиков
def measure_time(func, capacity, items):
    start = time.perf_counter()
    func(capacity, items)
    return time.perf_counter() - start


def build_plots():
    print("\nГрафики зависимости времени от числа предметов...")
    sizes = [5, 8, 10, 12, 14, 16, 18, 20]
    times_brute, times_greedy, times_dp = [], [], []

    for n in sizes:
        # случайные предметы: вес 1..10, ценность 1..20
        items = [(f"p{i}", (i * 7 % 10) + 1, (i * 13 % 20) + 1) for i in range(n)]
        capacity = 30

        times_brute.append(measure_time(brute_force, capacity, items))
        times_greedy.append(measure_time(greedy, capacity, items))
        times_dp.append(measure_time(knapsack_dp, capacity, items))

    plt.figure(figsize=(9, 5))
    plt.plot(sizes, times_brute,  'o-', label='Полный перебор O(2^n)')
    plt.plot(sizes, times_greedy, 's-', label='Жадный O(n log n)')
    plt.plot(sizes, times_dp,     '^-', label='ДП O(n*W)')
    plt.xlabel('Число предметов n')
    plt.ylabel('Время, секунды')
    plt.title('Рост времени работы алгоритмов')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('task2_plot.png', dpi=150)
    print("График сохранён в файл task2_plot.png")
    plt.show()


def main():
    print(" Задача о рюкзаке 0/1 ")
    capacity = int(input("Введите вместимость рюкзака: "))
    n = int(input("Сколько предметов? "))

    items = []
    for i in range(n):
        print(f"\nПредмет #{i + 1}:")
        name = input("  Название: ")
        w = int(input("  Вес: "))
        v = int(input("  Ценность: "))
        items.append((name, w, v))

    print("\n Результаты ")
    t0 = time.perf_counter()
    b_set, b_val = brute_force(capacity, items)
    t_brute = time.perf_counter() - t0
    print(f"1) Полный перебор:  {b_set} = {b_val}  (время {t_brute:.6f} с)")

    t0 = time.perf_counter()
    g_set, g_val = greedy(capacity, items)
    t_greedy = time.perf_counter() - t0
    print(f"2) Жадный алгоритм: {g_set} = {g_val}  (время {t_greedy:.6f} с)")

    t0 = time.perf_counter()
    d_set, d_val = knapsack_dp(capacity, items)
    t_dp = time.perf_counter() - t0
    print(f"3) Динамическое программирование: {d_set} = {d_val}  (время {t_dp:.6f} с)")

    print("\n Примеры ")
    # Жадный ошибается: берёт самый ценный по удельной ценности A, но теряет две средних
    items_bad = [("A", 6, 10), ("B", 5, 8), ("C", 5, 8)]
    cap_bad = 10
    print("Пример 1 (жадный НЕ оптимален):", items_bad, "W =", cap_bad)
    print("  жадный: ", greedy(cap_bad, items_bad))
    print("  ДП:     ", knapsack_dp(cap_bad, items_bad))

    # Жадный совпадает с оптимумом на этом наборе:
    # все предметы имеют одинаковую ценность, и жадный берёт самый тяжёлый из влезающих
    items_ok = [("A", 2, 10), ("B", 4, 10), ("C", 6, 10)]
    cap_ok = 6
    print("\nПример 2 (жадный оптимален):", items_ok, "W =", cap_ok)
    print("  жадный: ", greedy(cap_ok, items_ok))
    print("  ДП:     ", knapsack_dp(cap_ok, items_ok))

    build_plots()


if __name__ == "__main__":
    main()