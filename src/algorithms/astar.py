import heapq


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(maze):
    start = maze.get_start()
    goal = maze.get_goal()

    # (f, g, cell)  f = g + h
    heap = [(manhattan(start, goal), 0, start)]
    cost = {start: 0}
    parent = {start: None}
    visited = set()
    explored = []

    while heap:
        f, g, current = heapq.heappop(heap)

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

        for neighbor in maze.get_neighbors(current):
            new_g = g + 1

            if neighbor not in cost or new_g < cost[neighbor]:
                cost[neighbor] = new_g
                parent[neighbor] = current
                f_new = new_g + manhattan(neighbor, goal)
                heapq.heappush(heap, (f_new, new_g, neighbor))

    return [], explored
