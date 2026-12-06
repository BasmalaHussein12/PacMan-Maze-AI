import statistics
from .metrics import calculate_metrics


def benchmark_algorithm(algorithm, maze, runs=10):

    results = []

    for _ in range(runs):
        metrics = calculate_metrics(algorithm, maze)
        results.append(metrics)

    times = [result["execution_time"] for result in results]

    return {
        "average_time": statistics.mean(times),
        "fastest_time": min(times),
        "slowest_time": max(times),
        "average_nodes_explored": statistics.mean(
            result["nodes_explored"] for result in results
        ),
        "path_length": results[0]["path_length"],
        "path_cost": results[0]["path_cost"],
        "path_found": results[0]["path_found"]
    }
