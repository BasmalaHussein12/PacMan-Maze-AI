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
│   │
│   ├── game/
│   │   └── renderer.py
│   │
│   ├── maze/
│   │   ├── __init__.py
│   │   ├── maze.py
│   │   ├── maze_generator.py
│   │   └── maze_loader.py
│   │
│   ├── metrics/
│   │
│   ├── visualization/
│   │
│   └── main.py
│
├── tests/
│   ├── test_maze.py
│   ├── integration_test.py
│   ├── maze_test.py
│   ├── performance_test.py
│   ├── searching_test.py
│   └── test_metrics.py
│
├── requirements.txt
└── README.md
```

## Game UI Module

### UI Preview

![Pac-Man Maze AI Interface](assets/images/pacman-ui.png)

*The graphical interface showing the maze, Pac-Man, search visualization, and performance metrics.*

### Overview

The Game UI Module provides a graphical interface for the Pac-Man Maze AI project using **Pygame**.

It connects the search algorithms with the visual representation of the maze, allowing users to select an algorithm, execute the search process, and observe how the algorithm explores the maze and finds a solution.

The main goal of this module is to make the search process more interactive and easier to understand through graphical visualization.

### Features

- **Graphical Interface:** Displays the maze in an interactive Pygame window.
- **Maze Rendering:** Visualizes walls and walkable cells.
- **Start and Goal Visualization:** Displays the initial and target positions.
- **Algorithm Selection:** Allows users to select BFS, DFS, UCS, or A*.
- **Search Execution:** Runs the selected algorithm through the interface.
- **Explored Nodes Visualization:** Highlights the cells visited during the search.
- **Solution Path Visualization:** Displays the final path found by the algorithm.
- **Pac-Man Animation:** Animates Pac-Man moving along the discovered solution path.
- **Performance Metrics:** Displays information about the search execution.
- **Status Messages:** Provides feedback about the current search state.

### User Interface Components

**1. Maze Visualization**

The maze is displayed as a grid containing:

- Walls: Obstacles that Pac-Man cannot pass through.
- Walkable Cells: Available movement positions.
- Start Position: The initial position of Pac-Man.
- Goal Position: The destination Pac-Man needs to reach.
- Explored Nodes: Cells visited by the selected search algorithm.
- Solution Path: The final path returned by the algorithm.
- Ghosts: Decorative elements currently displayed inside the maze.

**2. Algorithm Selection**

Users can select one of the implemented search algorithms:

- BFS
- DFS
- UCS
- A*

**3. Run Search Button**

After selecting an algorithm, the user can execute the search process using the Run Search button.

The selected algorithm returns:

- The discovered solution path.
- The explored nodes.

The UI uses these results to visualize the search process.

**4. Pac-Man Animation**

After the search process finishes, Pac-Man moves along the discovered solution path.

This demonstrates how the algorithm's output can be translated into visible movement inside the maze.

**5. Performance Metrics**

The interface displays performance information to help evaluate and compare the implemented algorithms.

| Metric | Description |
|---|---|
| Execution Time | Time taken by the algorithm to complete the search. |
| Nodes Explored | Number of nodes visited during the search. |
| Path Length | Number of steps in the resulting solution path. |
| Path Cost | Total cost of the resulting path. |

### UI Implementation

The graphical interface is implemented in:

```text
src/game/renderer.py
```

The application entry point is:

```text
src/main.py
```

The UI integrates the following project modules:

```python
from src.algorithms import bfs, dfs, ucs, astar
from src.maze import Maze
from src.metrics import calculate_metrics
```

This integration allows the interface to execute the implemented algorithms, receive their results, and display them visually.

### UI Workflow

1. The application initializes the maze and graphical interface.
2. The user selects a search algorithm.
3. The user clicks Run Search.
4. The selected algorithm searches for a path from the start position to the goal.
5. The algorithm returns the explored nodes and solution path.
6. The interface visualizes the explored nodes and final path.
7. Pac-Man moves along the discovered path.
8. Performance metrics are displayed.

### Current UI Implementation Status

- [x] Pygame graphical interface.
- [x] Maze grid visualization.
- [x] Start and goal visualization.
- [x] Search algorithm selection.
- [x] Run Search functionality.
- [x] Explored nodes visualization.
- [x] Solution path visualization.
- [x] Pac-Man movement animation.
- [x] Performance metrics display.
- [x] Basic status messages.

**Note:** The ghosts are currently decorative elements. Dynamic ghost movement, collision detection, and ghost AI are not implemented yet.

### Future UI Enhancements

- Dynamic ghost movement.
- Ghost AI and pathfinding.
- Collision detection and player lives.
- Collectible pellets.
- Score system.
- Power pellets and additional gameplay mechanics.
- Sound effects.
- Advanced gameplay controls.

## Getting Started

### Requirements

- Python 3
- pytest (for running tests)
- Pygame (for the graphical game interface)

### Install Dependencies
### Run the Project

To run the PacMan Maze AI graphical interface locally:

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_LINK
```

**2. Navigate to the project directory**

```bash
cd PacMan-Maze-AI
```

**3. Install the required dependencies**

```bash
python -m pip install -r requirements.txt
```

**4. Run the application**

```bash
python -m src.main
```

The Pygame window will open, allowing you to select a search algorithm, run the search, visualize the explored nodes and solution path, and watch Pac-Man move toward the goal.

**Note:** Python 3 must be installed on your computer before running the project.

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

### Run the Graphical Interface

From the project root directory:

```bash
python -m src.main
```

## Running Tests

To run the Maze Module tests:

```bash
python -m pytest tests/test_maze.py -v
```

To run all available tests:

```bash
python -m pytest tests/ -v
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

*Note: These results refer to the Maze Module tests and manual checks, not necessarily the complete project test suite.*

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
- [x] A*

### Game UI Module

- [x] Pygame graphical interface
- [x] Maze rendering
- [x] Search algorithm integration
- [x] Explored nodes visualization
- [x] Solution path visualization
- [x] Pac-Man animation
- [x] Performance metrics display

### Remaining Integration Work

- [x] Connect the Maze Module with the search algorithms.
- [ ] Verify complete integration between the Maze object and game renderer.
- [ ] Perform end-to-end testing.

## Contribution

The project is developed using separate Git feature branches.

The Maze Module implementation is available on:

`feature/maze`

Its Pull Request is submitted for team review and merging into the main branch.

## Developers

**Maze Module:** Nourhan Gamal

**Game UI Module:** Basmala Hussein

**Algorithms Module:** Habiba Hossam

**Project:** PacMan Maze AI

**Focus:** Artificial Intelligence, Search Algorithms, Pathfinding, and Visualization.
