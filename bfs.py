# Practical 2: Implementing Breadth First Search

def BFS(graph, start):
    visited = []
    queue = []

    visited.append(start)
    queue.append(start)

    print("BFS:", end=" ")
    while queue:
        node = queue.pop(0)
        print(node, end=" ")

        for n in graph[node]:
            if n not in visited:
                visited.append(n)
                queue.append(n)  # <--- This line is essential!

def BFS_shortest_path(graph, start, goal):
    visited = [start]
    # The queue now stores paths, e.g., [['A']]
    queue = [[start]]

    if start == goal:
        return [start]

    while queue:
        # Get the first path from the queue
        path = queue.pop(0)
        # Get the last node from that path
        node = path[-1]

        for n in graph[node]:
            if n not in visited:
                # Create a NEW path including this neighbor
                new_path = list(path)
                new_path.append(n)

                # Check if we reached the goal
                if n == goal:
                    return new_path

                visited.append(n)
                queue.append(new_path)

# Example Graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

BFS(graph, 'A')
print()
print("Shortest Path:", BFS_shortest_path(graph, 'A', 'F'))
