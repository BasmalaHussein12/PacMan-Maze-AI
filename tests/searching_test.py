
import pytest

from src.maze.maze import Maze
from src.algorithms import bfs, dfs, ucs, astar


ALGORITHMS = [
    ("BFS", bfs),
    ("DFS", dfs),
    ("UCS", ucs),
    ("A*", astar)
]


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


def check_valid_path(maze, path):
    assert path
    assert path[0] == maze.get_start()
    assert path[-1] == maze.get_goal()

    for position in path:
        assert maze.is_walkable(position)

    for i in range(len(path) - 1):
        assert path[i + 1] in maze.get_neighbors(path[i])


@pytest.mark.parametrize("name,algorithm", ALGORITHMS)
def test_algorithm_finds_valid_path(name, algorithm, sample_maze):
    path, explored = algorithm(sample_maze)

    check_valid_path(sample_maze, path)
    assert explored
    assert len(explored) == len(set(explored))


@pytest.mark.parametrize("name,algorithm", ALGORITHMS)
def test_algorithm_when_no_path_exists(name, algorithm):
    grid = [
        [0, 1, 0],
        [1, 1, 1],
        [0, 1, 0]
    ]

    maze = Maze(grid, (0, 0), (2, 2))

    path, explored = algorithm(maze)

    assert path == []
    assert maze.get_goal() not in explored
    assert maze.get_start() in explored


@pytest.mark.parametrize("name,algorithm", ALGORITHMS)
def test_start_is_same_as_goal(name, algorithm):
    grid = [
        [0, 0],
        [0, 0]
    ]

    maze = Maze(grid, (0, 0), (0, 0))

    path, explored = algorithm(maze)

    assert path == [(0, 0)]
    assert explored == [(0, 0)]


def test_bfs_ucs_and_astar_find_optimal_paths(sample_maze):
    bfs_path, _ = bfs(sample_maze)

    for algorithm in [ucs, astar]:
        path, _ = algorithm(sample_maze)
        assert len(path) == len(bfs_path)


def test_dfs_path_is_valid_but_not_required_to_be_optimal(sample_maze):
    path, _ = dfs(sample_maze)

    check_valid_path(sample_maze, path)
