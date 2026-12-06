import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from algorithms import bfs, dfs, ucs, astar
from maze import Maze
from metrics import calculate_metrics, benchmark_algorithm

# Create a simple maze
maze = Maze(
    [
        [0, 0, 0, 0],
        [1, 1, 0, 1],
        [0, 0, 0, 0],
        [0, 1, 1, 0]
    ],
    (0, 0),
    (3, 3)
)

algorithms = {
    "BFS": bfs,
    "DFS": dfs,
    "UCS": ucs,
    "A*": astar
}

for name, algorithm in algorithms.items():

    print("\nAlgorithm:", name)

    result = calculate_metrics(algorithm, maze)

    print("Execution Time:", result["execution_time"])
    print("Nodes Explored:", result["nodes_explored"])
    print("Path Length:", result["path_length"])
    print("Path Cost:", result["path_cost"])
    print("Path Found:", result["path_found"])

    benchmark = benchmark_algorithm(algorithm, maze, runs=10)

    print("Average Time:", benchmark["average_time"])
