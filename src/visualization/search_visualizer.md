# AI Maze Solver Visualization

## Overview

This project visualizes four AI search algorithms solving the Pac-Man maze: **Breadth-First Search (BFS), Depth-First Search (DFS), Uniform-Cost Search (UCS), and A\***.

The visualization uses the original game's maze, start position, and goal. It shows how each algorithm explores the maze and finds a path to the goal.

## Algorithms

- **BFS:** Explores the maze level by level and finds the shortest path when all moves have equal cost.
- **DFS:** Explores one path as far as possible before backtracking. It may not find the shortest path.
- **UCS:** Expands the path with the lowest total cost so far.
- **A\*:** Uses the cost so far and a heuristic estimate of the remaining distance to guide its search toward the goal.

## Features

- Uses the same maze, start position, and goal as the original game.
- Animates explored cells as the algorithm searches.
- Moves Pac-Man along the final path to the goal.
- Displays search time, animation time, number of explored cells, and path length.
- Compares the performance of all four algorithms.
- Identifies the best algorithm based on path length, search time, and explored cells, and displays why it was selected.

## How to Run

Open a terminal in the project's main folder and run:

```bash
python -m src.visualization.search_visualizer
```

## Controls

- `1`: Select BFS
- `2`: Select DFS
- `3`: Select UCS
- `4`: Select A*
- `Enter`: Run the selected algorithm
- `C`: Compare all algorithms
- `R`: Reset the visualization
- `Esc`: Exit the program

## How It Works

Choose an algorithm and press **Enter** to start. The program displays the cells explored by the algorithm, then animates Pac-Man along the path it finds. Press **C** to compare all four algorithms on the same maze. The results show each algorithm's search time, explored cells, and path length, followed by the best-performing algorithm and the reason for its selection.

