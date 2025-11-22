def is_valid_sudoku(board, row, col, num):
    """
    Проверяет, можно ли поставить число num в клетку (row, col)
    """
    # Проверка строки
    for i in range(9):
        if board[row][i] == num:
            return False
    
    # Проверка столбца
    for i in range(9):
        if board[i][col] == num:
            return False
    
    # Проверка квадрата 3x3
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == num:
                return False
    
    return True

def solve_sudoku(board):
    """
    Решает судоку с помощью алгоритма backtracking
    """
    # Ищем первую пустую клетку (обозначенную 0)
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                # Пробуем поставить числа от 1 до 9
                for num in range(1, 10):
                    if is_valid_sudoku(board, i, j, num):
                        # Ставим число
                        board[i][j] = num
                        
                        # Рекурсивно решаем оставшуюся часть
                        if solve_sudoku(board):
                            return True
                        
                        # Если не получилось - откатываем (backtrack)
                        board[i][j] = 0
                
                # Если ни одно число не подошло - возвращаем False
                return False
    
    # Если нет пустых клеток - судоку решено
    return True

def print_sudoku(board):
    """
    Красиво выводит судоку
    """
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(board[i][j] if board[i][j] != 0 else ".", end=" ")
        print()

# Тестирование
sudoku_board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

print("Исходное судоку:")
print_sudoku(sudoku_board)

if solve_sudoku(sudoku_board):
    print("\nРешенное судоку:")
    print_sudoku(sudoku_board)
else:
    print("Решение не найдено!")