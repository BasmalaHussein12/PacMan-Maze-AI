# Search Algorithms Module

This module contains the four search algorithms used to solve the Pac-Man maze: **BFS**, **DFS**, **UCS**, and **A\***.

Each algorithm takes a `Maze` object, searches for a path from the start to the goal, and returns both the final path and the cells it explored.

## Files

```text
src/algorithms/
├── __init__.py
├── bfs.py
├── dfs.py
├── ucs.py
└── astar.py
```

## Usage

```python
from src.maze import generate_maze
from src.algorithms import bfs, dfs, ucs, astar

maze = generate_maze(15, 15, seed=42)

path, explored = bfs(maze)
```

All four functions have the same signature:

```python
path, explored = algorithm(maze)
```

## Input

| Parameter | Description |
|---|---|
| `maze` | A `Maze` object. The start and goal are read using `maze.get_start()` and `maze.get_goal()`, and the neighbors using `maze.get_neighbors(position)`. |

## Output

| Value | Type | Description |
|---|---|---|
| `path` | `list[(row, col)]` | The final path from start to goal. Empty list if no path exists. |
| `explored` | `list[(row, col)]` | All cells visited by the algorithm, in the order they were visited. Used by the visualization. |

All positions use the `(row, column)` format.

## Algorithms

### BFS (Breadth-First Search)

- **Data structure:** Queue (`collections.deque`)
- **Idea:** Explores the maze level by level, starting from the start cell.
- **Shortest path:** Yes (when every step costs 1).

### DFS (Depth-First Search)

- **Data structure:** Stack (list)
- **Idea:** Goes as deep as possible in one direction, then backtracks when it reaches a dead end.
- **Shortest path:** No. It finds a path, but not necessarily the shortest one.

### UCS (Uniform Cost Search)

- **Data structure:** Priority queue (`heapq`)
- **Idea:** Always expands the cell with the lowest total cost from the start. Each step costs 1.
- **Shortest path:** Yes.

### A\* (A-Star)

- **Data structure:** Priority queue (`heapq`)
- **Idea:** Like UCS, but the priority is `f = g + h`, where `g` is the cost from the start and `h` is the Manhattan distance to the goal.
- **Heuristic:** `h = |row1 - row2| + |col1 - col2|`
- **Shortest path:** Yes (the Manhattan heuristic is admissible on a 4-direction grid).

## Comparison

| Algorithm | Data Structure | Shortest Path? | Explores |
|---|---|---|---|
| BFS | Queue | Yes | Many cells |
| DFS | Stack | No | Depends on the maze |
| UCS | Priority Queue | Yes | Many cells |
| A* | Priority Queue + heuristic | Yes | Fewest cells |

## Test Results

Tested on the project's 13×15 maze (start `(1, 1)`, goal `(11, 13)`):

| Algorithm | Path Length | Cells Explored |
|---|---|---|
| BFS | 23 | 71 |
| DFS | 75 | 75 |
| UCS | 23 | 73 |
| A* | 23 | 40 |

Observations:

- BFS, UCS, and A* all find the shortest path (23 cells).
- DFS finds a much longer path (75 cells) because it does not guarantee the shortest route.
- A* explores the fewest cells thanks to the Manhattan heuristic.

## Notes

- The algorithms do not check walls or boundaries themselves. They rely on `maze.get_neighbors()` for all movement validation.
- Neighbors are returned in the order: up, down, left, right.
- A path length counts cells, not moves (a path of 23 cells means 22 moves).
