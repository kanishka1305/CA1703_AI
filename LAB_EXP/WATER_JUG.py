from collections import deque

# Function to solve Water Jug Problem
def water_jug_bfs(capacity1, capacity2, target):
    visited = set()
    queue = deque()

    # Initial state: both jugs are empty
    queue.append((0, 0, []))

    while queue:
        jug1, jug2, path = queue.popleft()

        if (jug1, jug2) in visited:
            continue

        visited.add((jug1, jug2))
        path = path + [(jug1, jug2)]

        # Goal check
        if jug1 == target or jug2 == target:
            return path

        # Generate all possible next states
        next_states = [
            (capacity1, jug2),                      # Fill Jug 1
            (jug1, capacity2),                      # Fill Jug 2
            (0, jug2),                             # Empty Jug 1
            (jug1, 0),                             # Empty Jug 2
            (jug1 - min(jug1, capacity2 - jug2),
             jug2 + min(jug1, capacity2 - jug2)),  # Pour Jug1 -> Jug2
            (jug1 + min(jug2, capacity1 - jug1),
             jug2 - min(jug2, capacity1 - jug1))   # Pour Jug2 -> Jug1
        ]

        for state in next_states:
            if state not in visited:
                queue.append((state[0], state[1], path))

    return None


# Main Program
jug1_capacity = 4
jug2_capacity = 3
target = 2

solution = water_jug_bfs(jug1_capacity, jug2_capacity, target)

if solution:
    print("Steps to obtain", target, "litres:")
    for step in solution:
        print(step)
else:
    print("No solution found.")
