
def longest_common_substring(s1, s2):
    """Возвращает длину и саму подстроку"""
    n, m = len(s1), len(s2)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    max_len = 0
    end_i = 0  # индекс конца подстроки в первой строке

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                if dp[i][j] > max_len:
                    max_len = dp[i][j]
                    end_i = i
            else:
                dp[i][j] = 0  # обрыв непрерывности

    # Восстанавливаем саму подстроку
    substring = s1[end_i - max_len : end_i] if max_len > 0 else ""
    return max_len, substring


def find_closest_word(typo, dictionary):
    best_word = None
    best_substr = ""
    max_len = -1

    print(f"\nСравниваем слово '{typo}' с вариантами:")
    
    for word in dictionary:
        length, substr = longest_common_substring(typo, word)
        print(f"  - '{word}': совпало '{substr}' (длина {length})")
        
        # Если нашли более длинную общую подстроку — обновляем рекорд
        if length > max_len:
            max_len = length
            best_word = word
            best_substr = substr
            
    return best_word, best_substr, max_len


if __name__ == "__main__":
    print(" ПОИСК САМОГО ПОХОЖЕГО СЛОВА ")
    
    typo = input("Введите слово с ошибкой: ")
    words_input = input("Введите список похожих слов: ")
    
    # Разделяем строку по запятой и убираем лишние пробелы
    dictionary = [w.strip() for w in words_input.split(',')]
    
    best_word, best_sub, length = find_closest_word(typo, dictionary)
    
    print("\n РЕЗУЛЬТАТ ")
    print(f"Самое похожее слово: '{best_word}'")
    print(f"Их наибольшая общая подстрока: '{best_sub}' (длина {length})")