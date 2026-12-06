
# AI Maze Solver Visualization

## Overview
This project visualizes four search algorithms solving the same Pac-Man maze: BFS, DFS, UCS, and A*.

The visualization uses the maze from the original game and shows how each algorithm explores the maze and finds a path from the Start to the Goal.

## Features
- Uses the same maze, start position, and goal as the game.
- Animates explored cells one by one.
- Moves Pac-Man along the found path to the goal.
- Displays search time, animation time, number of explored cells, and path length.
- Compares BFS, DFS, UCS, and A* using a comparison table.

## How to Run
Run the following command from the project folder:

```bash
python -m src.visualization.search_visualizer
```

## Controls
| Key | Action |
|---|---|
| `1` | Select BFS |
| `2` | Select DFS |
| `3` | Select UCS |
| `4` | Select A* |
| `Enter` | Run the selected algorithm |
| `C` | Compare all algorithms |
| `R` | Reset the visualization |
| `Esc` | Exit |

## How It Works
After selecting an algorithm and pressing `Enter`, the program runs the search and displays the explored cells gradually. Once the search is complete, Pac-Man follows the final path to the goal.

Pressing `C` runs all four algorithms on the same maze and displays their execution time, number of explored cells, and path length.

