# PacMan Maze AI

An AI-based Pac-Man maze project focused on exploring pathfinding algorithms and visualizing how they navigate through a maze.

## Project Overview

The project is designed to demonstrate how different search algorithms can solve a maze by finding a path from a starting position to a goal.

The system is organized into separate modules to make development, testing, and integration easier.

## Maze Module

The Maze Module provides the core maze representation and operations used by other project components.

### Features

- **Maze Representation:** Represents the maze using a 2D grid.
- **Position Management:** Stores and provides the start and goal positions.
- **Maze Validation:** Checks grid structure, cell values, and position validity.
- **Neighbor Detection:** Finds valid walkable neighboring cells in four directions.
- **Random Maze Generation:** Generates mazes using the Recursive Backtracking algorithm.
- **JSON File Handling:** Supports saving and loading maze configurations.
- **Unit Testing:** Includes automated tests using pytest.

## Maze Representation

The maze is represented as a 2D list.

| Value | Meaning |
|---|---|
| `0` | Walkable path |
| `1` | Wall |

Positions use the `(row, column)` format.

Example:

```python
grid = [
    [0, 0, 1],
    [1, 0, 1],
    [0, 0, 0]
]

start = (0, 0)
goal = (2, 2)
```

## Search Algorithms

The Algorithms Module contains four search algorithms that solve the maze.

| Algorithm | Data Structure | Finds Shortest Path? |
|---|---|---|
| BFS | Queue | Yes |
| DFS | Stack | No |
| UCS | Priority Queue (cost) | Yes |
| A* | Priority Queue (cost + Manhattan heuristic) | Yes |

Each algorithm takes a `Maze` object and returns `(path, explored)`:

- `path`: list of `(row, col)` from start to goal (empty list if no path exists)
- `explored`: list of `(row, col)` cells visited, in order

### Usage

```python
from src.maze import generate_maze
from src.algorithms import bfs, dfs, ucs, astar

maze = generate_maze(15, 15, seed=42)
path, explored = bfs(maze)
```


## Project Structure

```text
PacMan-Maze-AI/
│
├── assets/
│   └── images/
│
├── src/
│   ├── algorithms/
│   │   ├── __init__.py
│   │   ├── bfs.py
│   │   ├── dfs.py
│   │   ├── ucs.py
│   │   └── astar.py
│   ├── game/
│   ├── maze/
│   │   ├── __init__.py
│   │   ├── maze.py
│   │   ├── maze_generator.py
│   │   └── maze_loader.py
│   ├── metrics/
│   ├── visualization/
│   └── main.py
│
├── tests/
│   └── test_maze.py
│
├── requirements.txt
└── README.md
```

## Getting Started

### Requirements

- Python 3
- pytest (for running tests)
- Pygame (for the graphical game interface)

### Install Dependencies

From the project root directory, run:

```bash
python -m pip install -r requirements.txt
```

If you only need to run the Maze Module tests:

```bash
python -m pip install pytest
```

### Generate a Maze

```python
from src.maze import generate_maze

maze = generate_maze(15, 15, seed=42)

print(maze)
```

### Create a Maze Manually

```python
from src.maze import Maze

grid = [
    [0, 0, 1],
    [1, 0, 1],
    [0, 0, 0]
]

maze = Maze(
    grid=grid,
    start=(0, 0),
    goal=(2, 2)
)
```

### Get Valid Neighbors

```python
neighbors = maze.get_neighbors((0, 0))
print(neighbors)
```

### Save and Load a Maze

```python
from src.maze import generate_maze, save_maze, load_maze

maze = generate_maze(15, 15, seed=42)

save_maze(maze, "maze.json")

loaded_maze = load_maze("maze.json")
```

## Running Tests

To run the Maze Module tests:

```bash
python -m pytest tests/test_maze.py -v
```

### Test Coverage

The Maze Module includes 10 automated test cases covering:

1. Retrieving the start position.
2. Retrieving the goal position.
3. Detecting walls.
4. Validating positions.
5. Finding valid neighbors.
6. Checking neighbor ordering.
7. Rejecting an invalid start position.
8. Saving and loading maze configurations.
9. Generating mazes with valid dimensions and endpoints.
10. Checking connectivity between the start and goal.

### Test Results

**10 out of 10 automated tests passed.**

Three additional manual checks were also completed successfully:

- Generating and displaying a maze.
- Verifying neighbor detection.
- Rejecting even maze dimensions.

## Integration Guide

Other modules can use the Maze interface through:

```python
from src.maze import Maze, generate_maze
```

Important methods:

| Method | Purpose |
|---|---|
| `get_start()` | Returns the start position |
| `get_goal()` | Returns the goal position |
| `get_neighbors(position)` | Returns valid neighboring cells |
| `is_valid_position(position)` | Checks grid boundaries |
| `is_walkable(position)` | Checks whether a cell can be visited |
| `get_grid()` | Returns the maze grid |

Search algorithms should use `get_neighbors()` to explore valid movements instead of implementing their own wall and boundary checks.

All modules should follow the same coordinate convention: `(row, column)`.

## Development Status

### Maze Module

- [x] Maze representation
- [x] Position validation
- [x] Neighbor detection
- [x] Recursive Backtracking maze generation
- [x] JSON loading and saving
- [x] Automated tests
- [x] Manual verification

### Algorithms Module

- [x] BFS
- [x] DFS
- [x] UCS
- [x] A\*

### Remaining Integration Work

- [x] Connect the Maze Module with the search algorithms.
- [ ] Integrate the Maze object with the game renderer.
- [ ] Perform end-to-end testing.

## Contribution

The project is developed using separate Git feature branches.

The Maze Module implementation is available on:

`feature/maze`

Its Pull Request is submitted for team review and merging into the main branch.

## Developer

**Maze Module:** Nourhan Gamal

**Project:** PacMan Maze AI
