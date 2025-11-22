def count_vowels(s, index=0):
    """
    Рекурсивная функция для подсчета гласных букв в строке
    """
    # Базовый случай: дошли до конца строки
    if index == len(s):
        return 0
    
    # Определяем, является ли текущий символ гласной
    current_char = s[index].lower()
    vowels = 'aeiouаеёиоуыэюя'  # Английские и русские гласные
    
    # Если текущий символ - гласная, добавляем 1, иначе 0
    current_count = 1 if current_char in vowels else 0
    
    # Рекурсивный вызов для оставшейся части строки
    return current_count + count_vowels(s, index + 1)

# Тестирование
text = "Hello World! Привет мир!"
result = count_vowels(text)
print(f"Количество гласных в строке '{text}' = {result}")  # Вывод: 7