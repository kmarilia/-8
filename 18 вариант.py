def dfs_with_timestamps(graph, start_vertex):
    """
    Обход графа в глубину (DFS) с выводом времени входа и выхода для каждой вершины
    """
    visited = set()  # Множество посещенных вершин
    entry_time = {}  # Время входа в вершину
    exit_time = {}   # Время выхода из вершины
    timer = [0]      # Счетчик времени (используем список для передачи по ссылке)
    
    def dfs_recursive(vertex):
        """
        Вспомогательная рекурсивная функция DFS
        """
        # Отмечаем вершину как посещенную
        visited.add(vertex)
        # Записываем время входа
        entry_time[vertex] = timer[0]
        timer[0] += 1
        
        print(f"Вход в вершину {vertex} (время: {entry_time[vertex]})")
        
        # Рекурсивно посещаем всех соседей
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                dfs_recursive(neighbor)
        
        # Записываем время выхода
        exit_time[vertex] = timer[0]
        timer[0] += 1
        print(f"Выход из вершины {vertex} (время: {exit_time[vertex]})")
    
    # Запускаем DFS из стартовой вершины
    dfs_recursive(start_vertex)
    
    return entry_time, exit_time

# Тестирование
# Граф в виде списка смежности
graph = {
    1: [2, 3],
    2: [1, 4, 5],
    3: [1, 6],
    4: [2],
    5: [2],
    6: [3]
}

print("Обход графа в глубину с временными метками:")
entry, exit = dfs_with_timestamps(graph, 1)

print("\nИтоговые времена:")
for vertex in sorted(graph.keys()):
    print(f"Вершина {vertex}: вход={entry[vertex]}, выход={exit[vertex]}")