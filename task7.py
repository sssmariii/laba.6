
NOMINALS = [100, 50, 10, 4, 3, 1]


def greedy(amount):
    """Жадный алгоритм: берем самые крупные, пока не наберем сумму"""
    result = {}
    remaining = amount
    for coin in NOMINALS:
        if remaining >= coin:
            count = remaining // coin  # сколько таких монет влезет
            result[coin] = count
            remaining -= count * coin
    return result, sum(result.values())


def dp_min_coins(amount):
    """Алгоритм динамического программирования: минимальное число монет"""
    # dp[i] = минимальное число монет для суммы i
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0  # 0 рублей = 0 монет
    
    # track[i] = последняя добавленная монета для суммы i (для восстановления ответа)
    track = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in NOMINALS:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                track[i] = coin

    # Восстанавливаем ответ (какие монеты выдать)
    result = {}
    curr = amount
    while curr > 0:
        coin = track[curr]
        result[coin] = result.get(coin, 0) + 1
        curr -= coin

    return result, dp[amount]


if __name__ == "__main__":
    print(" БАНКОМАТ ")
    amount = int(input("Введите сумму для снятия: "))

    # 1. Жадный
    g_res, g_count = greedy(amount)
    print(f"\n1) Жадный алгоритм:")
    print(f"   Набор: {dict(sorted(g_res.items(), reverse=True))}")
    print(f"   Всего монет/купюр: {g_count}")

    # 2. ДП
    d_res, d_count = dp_min_coins(amount)
    print(f"\n2) Динамическое программирование:")
    print(f"   Набор: {dict(sorted(d_res.items(), reverse=True))}")
    print(f"   Всего монет/купюр: {d_count}")

    # 3. Демонстрация ошибки жадного
    print("\n Проверка примера, где жадный ошибается ")
    bad_amount = 6
    print(f"Сумма: {bad_amount}")
    g_bad, g_bad_c = greedy(bad_amount)
    d_bad, d_bad_c = dp_min_coins(bad_amount)
    print(f"Жадный: {dict(sorted(g_bad.items()))} (монет: {g_bad_c})")
    print(f"ДП:     {dict(sorted(d_bad.items()))} (монет: {d_bad_c})")