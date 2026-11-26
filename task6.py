
import random

# 1. Первый подходящий 
def first_fit(items):
    bins = []
    for item in items:
        placed = False
        for i in range(len(bins)):
            if bins[i] >= item:
                bins[i] -= item
                placed = True
                break
        if not placed:
            bins.append(1.0 - item)
    return len(bins)

# 2. Наиболее подходящий 
def best_fit(items):
    bins = []
    for item in items:
        best_idx = -1
        min_space = 2.0
        for i in range(len(bins)):
            if bins[i] >= item:
                space = bins[i] - item
                if space < min_space:
                    min_space = space
                    best_idx = i
        if best_idx != -1:
            bins[best_idx] -= item
        else:
            bins.append(1.0 - item)
    return len(bins)

# 3. Следующий подходящий 
def next_fit(items):
    if not items:
        return 0
    bins_count = 1
    current_capacity = 1.0
    for item in items:
        if current_capacity >= item:
            current_capacity -= item
        else:
            bins_count += 1
            current_capacity = 1.0 - item
    return bins_count

# 4. Наименее подходящий
def worst_fit(items):
    bins = []
    for item in items:
        worst_idx = -1
        max_space = -1.0
        for i in range(len(bins)):
            if bins[i] >= item:
                space = bins[i] - item
                if space > max_space:
                    max_space = space
                    worst_idx = i
        if worst_idx != -1:
            bins[worst_idx] -= item
        else:
            bins.append(1.0 - item)
    return len(bins)


if __name__ == "__main__":
    print(" Проверка на примере из задания ")
    items_example = [0.5, 0.7, 0.3, 0.9, 0.6, 0.8, 0.1, 0.4, 0.2, 0.5]
    print(f"Первый подходящий: {first_fit(items_example)} ящиков")
    print(f"Наиболее подходящий: {best_fit(items_example)} ящиков")
    print(f"Следующий подходящий: {next_fit(items_example)} ящиков")
    print(f"Наименее подходящий: {worst_fit(items_example)} ящиков")
    
    print("\n Случайные наборы (50, 100, 200, 500) ")
    random.seed(42) # Фиксируем случайность для одинакового результата
    
    sizes = [50, 100, 200, 500]
    
    print(f"{'N':>5} | {'Первый':>10} | {'Наиболее':>10} | {'Следующий':>10} | {'Наименее':>10}")
    print("-" * 60)
    
    for n in sizes:
        # Создаем случайные предметы от 0.1 до 0.9
        items = [round(random.uniform(0.1, 0.9), 1) for _ in range(n)]
        
        ff = first_fit(items)
        bf = best_fit(items)
        nf = next_fit(items)
        wf = worst_fit(items)
        
        print(f"{n:>5} | {ff:>10} | {bf:>10} | {nf:>10} | {wf:>10}")