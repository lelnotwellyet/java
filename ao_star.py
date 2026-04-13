# Practical 8: Implementing AO* Algorithm

graph = {
    'A': [[('B', 1), ('C', 2)], [('D', 1)]],
    'B': [[('E', 1)], [('F', 1)]]
}

h = {
    'A': 10,
    'B': 6,
    'C': 2,
    'D': 4,
    'E': 1,
    'F': 3
}

solution = {}

def ao(n):
    # If node is terminal
    if n not in graph:
        return h[n]

    # Compute minimum cost among AND groups
    min_cost = float('inf')
    best_group = None

    for group in graph[n]:
        cost = 0
        for child, weight in group:
            cost += weight + ao(child)
        if cost < min_cost:
            min_cost = cost
            best_group = group

    h[n] = min_cost
    solution[n] = best_group
    return min_cost

# Run AO* from A
cost = ao('A')
print("Minimum Cost:", cost)
print("Solution Graph:")
for node in solution:
    print(node, "->", solution[node])
