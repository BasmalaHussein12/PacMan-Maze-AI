import heapq


def ucs(maze):
    start = maze.get_start()
    goal = maze.get_goal()

    heap = [(0, start)]
    cost = {start: 0}
    parent = {start: None}
    visited = set()
    explored = []

    while heap:
        current_cost, current = heapq.heappop(heap)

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
            new_cost = current_cost + 1  # كل خطوة تكلفتها 1

            if neighbor not in cost or new_cost < cost[neighbor]:
                cost[neighbor] = new_cost
                parent[neighbor] = current
                heapq.heappush(heap, (new_cost, neighbor))

    return [], explored
