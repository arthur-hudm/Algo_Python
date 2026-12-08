def bubble_sort(arr):
    result = arr[:]
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def bfs(graph, start):
    visited = {start}
    queue = [start]
    order = []
    while queue:
        vertex = queue.pop(0)
        order.append(vertex)
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


numbers = [34, 10, 98, 20, 76]
sorted_numbers = bubble_sort(numbers)
print(f"Завдання 1: {sorted_numbers}")

idx_76 = binary_search(sorted_numbers, 76)
idx_50 = binary_search(sorted_numbers, 50)
print(f"Завдання 2: індекс 76 => {idx_76}; індекс 50 => {idx_50}")

graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": [],
}
bfs_result = bfs(graph, "A")
print(f"Завдання 3: {bfs_result}")