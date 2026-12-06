# AI Maze Solver Visualization

## Overview

This project visualizes four AI search algorithms solving the Pac-Man maze: **Breadth-First Search (BFS), Depth-First Search (DFS), Uniform-Cost Search (UCS), and A\***.

The visualization uses the original game's maze, start position, and goal. It shows how each algorithm explores the maze and finds a path to the goal.

## The Four Search Algorithms

### 1. Breadth-First Search (BFS)

BFS explores the maze level by level, checking all nearby cells before moving farther away.

**Pros**
- Finds the shortest path when every move has the same cost.
- Complete: finds a solution if one exists in a finite maze.

**Cons**
- Can explore many cells before reaching the goal.
- May use a lot of memory to store cells waiting to be explored.

### 2. Depth-First Search (DFS)

DFS follows one path as far as possible. If it reaches a dead end, it backtracks and tries another path.

**Pros**
- Can find a solution without exploring every possible path.
- Usually requires less memory than BFS.

**Cons**
- Does not guarantee the shortest path.
- May spend time exploring a long path that leads away from the goal.

### 3. Uniform-Cost Search (UCS)

UCS expands the path with the lowest total cost so far. It considers the cost of reaching each cell rather than simply how close it is to the goal.

**Pros**
- Finds the least-cost path when movement costs are non-negative.
- Works well when different moves have different costs.

**Cons**
- May explore many cells before finding the goal.
- Needs to track and update the costs of possible paths.

### 4. A* Search

A* uses the cost of the path so far and a heuristic estimate of the remaining distance to the goal. This helps guide the search toward promising routes.

**Pros**
- Can find an optimal path when its heuristic is appropriate.
- Often explores fewer cells than uninformed algorithms such as BFS and UCS.

**Cons**
- Its performance depends on the quality of the heuristic.
- Must store path costs and priority information, which can require extra memory.

## Features

- Uses the same maze, start position, and goal as the original game.
- Animates explored cells as the algorithm searches.
- Moves Pac-Man along the final path to the goal.
- Displays search time, animation time, number of explored cells, and path length.
- Compares the performance of all four algorithms.
- Identifies the best algorithm based on path length, search time, and explored cells, and displays why it was selected.

## Code File Overview

The main visualization code is in src/visualization/search_visualizer.py.

Setup: Imports the algorithms and maze, then initializes the screen, colors, fonts, and starting values.

Drawing functions: Draw the maze, Pac-Man, start and goal points, statistics, and comparison table.

run_search(): Runs the selected algorithm and saves its path, explored cells, and search time.

compare_algorithms(): Runs all four algorithms, records their results, and selects the best one.

update_animation(): Shows explored cells gradually, then moves Pac-Man along the found path.

reset(): Clears the current search and comparison results.

run(): Handles keyboard input and keeps the visualization running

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

Choose an algorithm and press **Enter** to start. The program displays the cells explored by the algorithm, then animates Pac-Man along the path it finds.

Press **C** to compare all four algorithms on the same maze. The comparison displays each algorithm's search time, explored cells, and path length. It then identifies the best result using this order:

1. Shortest path
2. Fastest search time when path lengths are equal
3. Fewest explored cells when the first two results are equal

The best result is specific to this maze and comparison. Different algorithms may perform better on different mazes.

