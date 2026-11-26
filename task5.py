# Самая длинная общая ПОДПОСЛЕДОВАТЕЛЬНОСТЬ (LCS) для поиска похожего слова

def lcs_length_and_string(s1, s2):
    n, m = len(s1), len(s2)
    # dp[i][j] — длина LCS для первых i символов s1 и j символов s2
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1  # символы совпали
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])  # не совпали

    # Восстановление самой подпоследовательности (обратный ход)
    lcs_str = []
    i, j = n, m
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            lcs_str.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    lcs_str.reverse()
    return dp[n][m], "".join(lcs_str)


def find_best_word(typo, dictionary):
    # Переменные для хранения текущего рекорда (лучшего совпадения)
    best_word = None # самое похожее слово
    best_subseq = ""  # их общая подпоследовательность
    max_len = -1

    print(f"\nСравниваем '{typo}' с вариантами:")
    for word in dictionary:
        length, subseq = lcs_length_and_string(typo, word)
        print(f"  - '{word}': подпоследовательность '{subseq}' (длина {length})")

       # Если текущее слово совпало лучше, чем предыдущий рекорд — запоминаем его
        if length > max_len:
            max_len = length
            best_word = word
            best_subseq = subseq # обновляем лучшую подпоследовательность

    return best_word, best_subseq, max_len


if __name__ == "__main__":
    print("ПОИСК СЛОВА ЧЕРЕЗ ПОДПОСЛЕДОВАТЕЛЬНОСТЬ ")
    
    typo = input("Введите слово с ошибкой: ")
    words_input = input("Введите список слов: ")
    
    dictionary = [w.strip() for w in words_input.split(',')]
    
    best_word, best_sub, length = find_best_word(typo, dictionary)
    
    print("\n Результат ")
    print(f"Самое похожее слово: '{best_word}'")
    print(f"Их общая подпоследовательность: '{best_sub}' (длина {length})")