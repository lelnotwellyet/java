# Practical 1: Implementing Depth First Search

def dfs(graph, node, visited):
    print("Visiting:", node)
    visited.add(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

# Added commas between dictionary items
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

# Initialize the set and call the function
visited_nodes = set()
print("DFS Traversal")
dfs(graph, 'A', visited_nodes)
