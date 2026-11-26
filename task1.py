
def knapsack_01(capacity, items):
    # items: (название, вес, ценность)
    n = len(items)  # число предметов
    # dp[i][w] = макс. ценность из первых i предметов при вместимости w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):                 # перебираю предметы
        name, weight, value = items[i - 1]
        for w in range(capacity + 1):          # перебираю вместимость 0..6
            if weight <= w:                    # предмет помещается
                # беру максимум: не брать предмет или взять его
                dp[i][w] = max(dp[i - 1][w],
                               dp[i - 1][w - weight] + value)
            else:                              # не помещается — не брать
                dp[i][w] = dp[i - 1][w]

    # Обратный ход: восстанавливаю, какие предметы взяты
    chosen = []
    w = capacity
    for i in range(n, 0, -1):                  # иду с последнего к первому
        if dp[i][w] != dp[i - 1][w]:           # значение изменилось → предмет взят
            name, weight, value = items[i - 1]
            chosen.append((name, weight, value))
            w -= weight                        # уменьшаю оставшуюся вместимость
    chosen.reverse()                           # возвращаю порядок 1→5

    return dp, dp[n][capacity], chosen


def print_table(dp, items, capacity):
    
    header = "i\\w | " + " ".join(f"{w:>4}" for w in range(capacity + 1))
    print(header)
    print("-" * len(header))
    for i in range(len(dp)):
        label = "0     " if i == 0 else f"{i} {items[i-1][0][:6]}"
        row = " ".join(f"{v:>4}" for v in dp[i])
        print(f"{label:<7}| {row}")


def main():
    # Данные варианта 2: (название, вес, ценность)
    items = [
        ("вода",   1, 10),
        ("книга",  2, 3),
        ("еда",    2, 9),
        ("куртка", 1, 5),
        ("камера", 4, 6),
    ]
    capacity = 6                               

    dp, best_value, chosen = knapsack_01(capacity, items)

    print("Таблица динамического программирования (вариант 2):")
    print_table(dp, items, capacity)
    print()
    print(f"Максимальная ценность: {best_value}")  
    print("Оптимальный набор:")
    total_w = total_v = 0
    for name, w, v in chosen:
        print(f"  - {name}: вес {w}, ценность {v}")
        total_w += w
        total_v += v
    print(f"Суммарный вес: {total_w} / {capacity}")    
    print(f"Суммарная ценность: {total_v}")            


if __name__ == "__main__":
    main()