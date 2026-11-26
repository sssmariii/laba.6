
def longest_common_substring(s1, s2):
    n, m = len(s1), len(s2)
    # dp[i][j] — длина непрерывной подстроки, заканчивающейся на s1[i-1] и s2[j-1]
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    max_len = 0   # тут храним максимальную длину
    end_i = 0     # индекс конца подстроки в первой строке (чтобы потом вытащить слово)

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]:       # символы совпали
                dp[i][j] = dp[i - 1][j - 1] + 1   # берем по диагонали + 1
                if dp[i][j] > max_len:
                    max_len = dp[i][j]
                    end_i = i
            else:
                dp[i][j] = 0                 # не совпали — обнуляем (обрыв непрерывности)

    # Вытаскиваем саму подстроку из первой строки
    result = s1[end_i - max_len : end_i] if max_len > 0 else ""
    return dp, max_len, result


def print_table(dp, s1, s2):
    
    print("      " + " ".join(f"{ch:>3}" for ch in s2))
    print("    " + "-" * (4 * (len(s2) + 1)))
    for i in range(len(s1) + 1):
        label = " " if i == 0 else s1[i - 1]
        row = " ".join(f"{v:>3}" for v in dp[i])
        print(f"{label:>3} |{row}")


if __name__ == "__main__":
    s1 = "blue"
    s2 = "clue"

    dp, length, substring = longest_common_substring(s1, s2)

    print(f"Строка 1: {s1}")
    print(f"Строка 2: {s2}")
    print("\nТаблица динамического программирования:")
    print_table(dp, s1, s2)

    print(f"\nДлина самой длинной общей подстроки: {length}")
    print(f"Сама подстрока: '{substring}'")