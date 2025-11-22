def generate_binary_strings(n, current=""):
    """
    Рекурсивная функция для генерации всех бинарных строк длины n
    """
    # Базовый случай: достигли нужной длины строки
    if len(current) == n:
        return [current]
    
    # Рекурсивный случай: добавляем '0' и '1' к текущей строке
    result = []
    # Генерируем строки, добавляя '0'
    result.extend(generate_binary_strings(n, current + "0"))
    # Генерируем строки, добавляя '1'
    result.extend(generate_binary_strings(n, current + "1"))
    
    return result

# Тестирование
n = 3
binary_strings = generate_binary_strings(n)
print(f"Все бинарные строки длины {n}:")
for i, bs in enumerate(binary_strings):
    print(f"{i+1}: {bs}")
# Вывод: 000, 001, 010, 011, 100, 101, 110, 111