
import pytest

from src.maze.maze import Maze
from src.maze.maze_generator import generate_maze
from src.maze.maze_loader import load_maze, save_maze


@pytest.fixture
def sample_maze():
    grid = [
        [0, 0, 1, 0],
        [1, 0, 1, 0],
        [0, 0, 0, 0],
        [0, 1, 1, 0]
    ]

    return Maze(
        grid=grid,
        start=(0, 0),
        goal=(3, 3)
    )


def test_get_start(sample_maze):
    assert sample_maze.get_start() == (0, 0)


def test_get_goal(sample_maze):
    assert sample_maze.get_goal() == (3, 3)


def test_is_wall(sample_maze):
    assert sample_maze.is_wall((0, 2))
    assert not sample_maze.is_wall((0, 0))


def test_invalid_position(sample_maze):
    assert not sample_maze.is_valid_position((10, 10))
    assert not sample_maze.is_valid_position((-1, 0))


def test_get_neighbors(sample_maze):
    neighbors = sample_maze.get_neighbors((0, 1))

    assert (0, 0) in neighbors
    assert (1, 1) in neighbors
    assert (0, 2) not in neighbors


def test_get_neighbors_order(sample_maze):
    assert sample_maze.get_neighbors((0, 0)) == [(0, 1)]


def test_invalid_start():
    grid = [
        [1, 0],
        [0, 0]
    ]

    with pytest.raises(ValueError):
        Maze(grid, (0, 0), (1, 1))


def test_save_and_load_maze(sample_maze, tmp_path):
    file_path = tmp_path / "sample.json"

    save_maze(sample_maze, file_path)

    loaded_maze = load_maze(file_path)

    assert loaded_maze.get_start() == sample_maze.get_start()
    assert loaded_maze.get_goal() == sample_maze.get_goal()
    assert loaded_maze.get_grid() == sample_maze.get_grid()


def test_generate_maze():
    maze = generate_maze(15, 15, seed=42)

    assert maze.get_rows() == 15
    assert maze.get_cols() == 15
    assert maze.is_walkable(maze.get_start())
    assert maze.is_walkable(maze.get_goal())


def test_generated_maze_is_connected():
    maze = generate_maze(15, 15, seed=42)

    visited = {maze.get_start()}
    queue = [maze.get_start()]

    while queue:
        current = queue.pop(0)

        for neighbor in maze.get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    assert maze.get_goal() in visited
