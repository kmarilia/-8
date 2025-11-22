def find_max(arr, index=0):
    """
    Рекурсивная функция для нахождения максимального элемента в массиве
    """
    # Базовый случай: дошли до последнего элемента
    if index == len(arr) - 1:
        return arr[index]
    
    # Рекурсивный случай: сравниваем текущий элемент с максимумом из оставшейся части
    current = arr[index]
    rest_max = find_max(arr, index + 1)
    
    return current if current > rest_max else rest_max

# Тестирование
array = [3, 7, 2, 9, 1, 8, 5]
result = find_max(array)
print(f"Максимальный элемент в массиве {array} = {result}")  # Вывод: 9