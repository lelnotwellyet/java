# Practical 7: Implementing A* Algorithm

import heapq

graph = {
    'A': [('B', 1), ('C', 1)],
    'B': [('D', 1), ('E', 5)],
    'C': [('F', 2)],
    'D': [],
    'E': [],
    'F': []
}

h = {'A': 6, 'B': 4, 'C': 4, 'D': 0, 'E': 0, 'F': 0}

def a_star(start, goal):
    pq = [(h[start], 0, start, [])]  # (f, g, node, path)
    visited = set()

    while pq:
        f, g, node, path = heapq.heappop(pq)

        if node in visited:
            continue
        visited.add(node)
        path = path + [node]

        if node == goal:
            return path, g

        for neighbor, cost in graph[node]:
            if neighbor not in visited:
                heapq.heappush(pq, (g + cost + h[neighbor],
                                     g + cost,
                                     neighbor,
                                     path))
    return None

path, cost = a_star('A', 'F')
print("Path:", path)
print("Cost:", cost)
