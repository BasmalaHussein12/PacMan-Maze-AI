def dfs(maze):
    start = maze.get_start()
    goal = maze.get_goal()

    stack = [start]
    visited = set()
    parent = {start: None}
    explored = []

    while stack:
        current = stack.pop()

        if current in visited:
            continue
        visited.add(current)
        explored.append(current)

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            return path, explored

        for neighbor in reversed(maze.get_neighbors(current)):
            if neighbor not in visited:
                parent[neighbor] = current
                stack.append(neighbor)

    return [], explored
