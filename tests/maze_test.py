
import pytest

from src.maze.maze import Maze


@pytest.fixture
def sample_maze():
    grid = [
        [0, 0, 1, 0],
        [1, 0, 1, 0],
        [0, 0, 0, 0],
        [0, 1, 1, 0]
    ]

    return Maze(grid, (0, 0), (3, 3))


def test_maze_dimensions(sample_maze):
    assert sample_maze.get_rows() == 4
    assert sample_maze.get_cols() == 4


def test_start_and_goal(sample_maze):
    assert sample_maze.get_start() == (0, 0)
    assert sample_maze.get_goal() == (3, 3)


def test_start_and_goal_are_walkable(sample_maze):
    assert sample_maze.is_walkable(sample_maze.get_start())
    assert sample_maze.is_walkable(sample_maze.get_goal())


def test_invalid_start():
    grid = [
        [1, 0],
        [0, 0]
    ]

    with pytest.raises(ValueError):
        Maze(grid, (0, 0), (1, 1))


def test_invalid_goal():
    grid = [
        [0, 0],
        [0, 1]
    ]

    with pytest.raises(ValueError):
        Maze(grid, (0, 0), (1, 1))


def test_invalid_row_lengths():
    grid = [
        [0, 0],
        [0]
    ]

    with pytest.raises(ValueError):
        Maze(grid, (0, 0), (0, 1))


def test_invalid_cell_value():
    grid = [
        [0, 2],
        [0, 0]
    ]

    with pytest.raises(ValueError):
        Maze(grid, (0, 0), (1, 1))


def test_neighbors(sample_maze):
    neighbors = sample_maze.get_neighbors((0, 1))

    assert (0, 0) in neighbors
    assert (1, 1) in neighbors
    assert (0, 2) not in neighbors


def test_wall_detection(sample_maze):
    assert sample_maze.is_wall((0, 2))
    assert not sample_maze.is_wall((0, 0))


def test_invalid_position(sample_maze):
    assert not sample_maze.is_valid_position((10, 10))
    assert not sample_maze.is_valid_position((-1, 0))


def test_get_grid_returns_copy(sample_maze):
    grid = sample_maze.get_grid()
    grid[0][0] = 1

    assert sample_maze.get_cell((0, 0)) == 0
