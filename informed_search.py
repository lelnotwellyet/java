# Practical 6: Implementation of informed search
# Missionaries and Cannibals Problem

from collections import deque

start = (3, 3, 0)  # missionaries, cannibals and boat position
goal = (0, 0, 1)

moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]

queue = deque([(start, [start])])
visited = set()

while queue:
    (m, c, b), path = queue.popleft()

    if (m, c, b) == goal:
        print("Solution")
        for step in path:
            print(step)
        break

    if (m, c, b) in visited:
        continue

    visited.add((m, c, b))

    for dm, dc in moves:
        if b == 0:
            nm, nc, nb = m - dm, c - dc, 1
        else:
            nm, nc, nb = m + dm, c + dc, 0

        if 0 <= nm <= 3 and 0 <= nc <= 3:
            rm, rc = 3 - nm, 3 - nc
            if (nm == 0 or nm >= nc) and (rm == 0 or rm >= rc):
                queue.append(((nm, nc, nb), path + [(nm, nc, nb)]))
