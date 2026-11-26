
NOMINALS = [100, 50, 10, 4, 3, 1]

def get_min_bills(amount, limits):
    """Ищет минимальный набор купюр с учетом лимитов банкомата"""
    # dp[i] = минимальное количество купюр для суммы i
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    # track[i] = список использованных купюр для суммы i
    track = [[] for _ in range(amount + 1)]

    # Временные лимиты, чтобы не превысить запасы банкомата
    current_limits = limits.copy()

    for i in range(1, amount + 1):
        for coin in NOMINALS:
            if coin <= i and current_limits[coin] > 0:
                # Если добавляем монету, и это уменьшает количество — обновляем
                if dp[i - coin] + 1 < dp[i]:
                    # Проверяем, не превысили ли мы лимит для этой монеты
                    count_in_track = track[i - coin].count(coin)
                    if count_in_track < limits[coin]:
                        dp[i] = dp[i - coin] + 1
                        track[i] = track[i - coin] + [coin]

    if dp[amount] == float('inf'):
        return None  # Выдать невозможно
    
    return track[amount]


def print_limits(limits):
    
    res = ", ".join(f"{n}р: {limits[n]} шт" for n in NOMINALS if limits[n] > 0)
    print(f"  [Остаток в банкомате: {res}]")


if __name__ == "__main__":
    print(" БАНКОМАТ С ОГРАНИЧЕННЫМ ЗАПАСОМ ")
    
    # 1. Ввод изначального запаса банкомата
    print("\nВведите изначальное количество купюр в банкомате:")
    limits = {}
    for n in NOMINALS:
        limits[n] = int(input(f"  Номинал {n}: "))

    # 2. Ввод количества клиентов
    num_clients = int(input("\nСколько клиентов в очереди? "))
    
    clients = []
    for i in range(num_clients):
        amount = int(input(f"  Сколько хочет снять клиент #{i+1}? "))
        clients.append(amount)

    # 3. Обработка очереди
    print("\n НАЧАЛО РАБОТЫ ")
    for i, amount in enumerate(clients, 1):
        print(f"\nКлиент #{i} хочет снять {amount} руб.")
        
        # Ищем набор
        bills = get_min_bills(amount, limits)
        
        if bills is None:
            print("   ОТКАЗ: невозможно выдать сумму из-за нехватки купюр!")
        else:
            # Считаем, сколько каких купюр выдали
            issued = {}
            for b in bills:
                issued[b] = issued.get(b, 0) + 1
            
            # Вычитаем из запасов
            for b, count in issued.items():
                limits[b] -= count
                
            print(f"  ✅ Выдано: {dict(sorted(issued.items(), reverse=True))}")
            print_limits(limits)