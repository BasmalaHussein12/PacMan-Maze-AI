
import pytest

from src.maze.maze import Maze
from src.algorithms import bfs, dfs, ucs, astar
from src.metrics import benchmark_algorithm


@pytest.fixture
def sample_maze():
    grid = [
        [0, 0, 0, 0, 0],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 1, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0]
    ]

    return Maze(grid, (0, 0), (4, 4))


def test_performance_comparison(sample_maze):

    algorithms = {
        "BFS": bfs,
        "DFS": dfs,
        "UCS": ucs,
        "A*": astar
    }

    results = {}

    for name, algorithm in algorithms.items():

        result = benchmark_algorithm(
            algorithm,
            sample_maze,
            runs=10
        )

        results[name] = result

        assert result["path_found"] is True
        assert result["average_time"] >= 0
        assert result["average_nodes_explored"] > 0
        assert result["path_length"] is not None
        assert result["path_cost"] is not None

    print("\n========== PERFORMANCE COMPARISON ==========")

    print(
        f"{'Algorithm':<12}"
        f"{'Avg Time (us)':<18}"
        f"{'Nodes Explored':<18}"
        f"{'Path Length':<15}"
        f"{'Path Cost':<12}"
    )

    for name, result in results.items():

        print(
            f"{name:<12}"
            f"{result['average_time'] * 1_000_000:<18.2f}"
            f"{result['average_nodes_explored']:<18.2f}"
            f"{result['path_length']:<15}"
            f"{result['path_cost']:<12}"
        )

    # BFS, UCS and A* should find optimal paths
    assert results["BFS"]["path_length"] == results["UCS"]["path_length"]
    assert results["BFS"]["path_length"] == results["A*"]["path_length"]

    # With unit movement cost, path cost equals path length
    for result in results.values():
        assert result["path_cost"] == result["path_length"]
