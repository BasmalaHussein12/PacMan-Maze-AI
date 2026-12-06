import time


def calculate_metrics(algorithm, maze):
    start_time = time.perf_counter()

    path, explored = algorithm(maze)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    nodes_explored = len(explored)

    if path:
        path_length = len(path) - 1
        path_cost = path_length
    else:
        path_length = None
        path_cost = None

    return {
        "execution_time": execution_time,
        "nodes_explored": nodes_explored,
        "path_length": path_length,
        "path_cost": path_cost,
        "path_found": bool(path)
    }
