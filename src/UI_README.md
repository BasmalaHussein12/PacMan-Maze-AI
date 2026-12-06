# Pac-Man AI Maze Solver – UI Module

## 1. Overview

The UI Module is responsible for providing a graphical interface for the Pac-Man Maze Solver project using **Pygame**.

It connects the maze representation, search algorithms, and performance metrics into an interactive visual environment.

The main purpose is to allow users to select a search algorithm, execute it, visualize the explored nodes and final path, and observe Pac-Man moving toward the goal.

---

## 2. File Structure

```text
src/
└── game/
    └── renderer.py
```

### `renderer.py`

This is the main graphical interface implementation.

It handles:
- Pygame initialization and window creation.
- Maze rendering.
- Pac-Man, ghosts, and goal rendering.
- Search algorithm selection.
- Search execution.
- Explored nodes and path visualization.
- Pac-Man movement animation.
- Performance metrics display.
- Mouse and keyboard events.

---

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pygame | Graphical interface and animation |
| Search Algorithms | BFS, DFS, UCS, and A* |
| Maze Module | Maze representation |
| Metrics Module | Algorithm performance evaluation |

---

## 4. UI Components

### 4.1 Main Window

The interface uses a Pygame window with a resolution of:

```python
1100 x 760
```

The window is divided into two main sections:

- **Maze Panel:** Displays the maze, Pac-Man, ghosts, goal, explored nodes, and solution path.
- **Control Panel:** Displays algorithm selection, the Run Search button, status messages, and performance metrics.

### 4.2 Maze Visualization

The maze is represented as a 2D grid.

```python
0 = Path
1 = Wall
```

Each cell is rendered using Pygame rectangles.

The interface uses different colors to distinguish:
- Walls.
- Empty paths.
- Explored nodes.
- Final solution path.
- Pac-Man.
- Goal.

### 4.3 Pac-Man

Pac-Man is initially positioned at:

```python
start = (1, 1)
```

His destination is:

```python
goal = (11, 13)
```

Pac-Man is rendered as a yellow circle with a mouth.

After a successful search, he moves along the calculated solution path.

### 4.4 Ghosts

Three ghosts are currently displayed as graphical elements inside the maze.

They are currently decorative objects and do not have independent movement or collision detection.

---

## 5. Search Algorithm Integration

The UI imports the four search algorithms:

```python
from src.algorithms import bfs, dfs, ucs, astar
```

They are stored in a dictionary:

```python
self.algorithm_functions = {
    "BFS": bfs,
    "DFS": dfs,
    "UCS": ucs,
    "A*": astar
}
```

This allows the interface to execute the selected algorithm dynamically.

### Search Workflow

1. The user selects an algorithm.
2. The user clicks the Run Search button.
3. The UI retrieves the selected algorithm.
4. The algorithm receives the Maze object.
5. The algorithm returns:

```python
path, explored
```

6. The UI visualizes the explored nodes.
7. The final path is highlighted.
8. Pac-Man starts moving toward the goal.

### Main Function

```python
def run_search(self):
```

This function is responsible for executing the selected search algorithm and handling its results.

It also includes error handling for failed searches and metrics calculation.

---

## 6. Search Visualization

The UI visualizes two important search results.

### Explored Nodes

These represent the nodes visited by the search algorithm during execution.

They are displayed using a light blue color.

### Solution Path

This represents the path returned by the selected algorithm.

It is highlighted using green.

The final path is drawn on top of the explored nodes to make it visually distinguishable.

---

## 7. Pac-Man Animation

The animation is controlled by:

```python
self.animation_index
self.animation_timer
self.animation_delay
```

The `update_animation()` function updates Pac-Man's position gradually.

Instead of moving directly to the goal, Pac-Man follows the positions stored in the returned path.

The animation uses elapsed time to control movement speed.

---

## 8. Performance Metrics Integration

The UI integrates with the Metrics Module:

```python
from src.metrics import calculate_metrics
```

After executing a search, the interface requests performance information.

The displayed metrics include:

| Metric | Description |
|---|---|
| Execution Time | Time taken by the algorithm |
| Nodes Explored | Number of explored nodes |
| Path Length | Number of positions in the returned path |
| Path Cost | Total cost of the returned path |

These values allow users to compare the behavior and performance of different search algorithms.

---

## 9. User Interaction

### Mouse Controls

| Action | Function |
|---|---|
| Click BFS | Select Breadth-First Search |
| Click DFS | Select Depth-First Search |
| Click UCS | Select Uniform-Cost Search |
| Click A* | Select A* Search |
| Click Run Search | Execute the selected algorithm |

### Keyboard Controls

| Key | Action |
|---|---|
| ESC | Exit the application |

---

## 10. Status Messages and Error Handling

The interface displays status messages to communicate the current state of the application.

Examples:

- Select an algorithm, then press Run Search.
- BFS selected.
- Running BFS...
- BFS: Path found! Animating...
- BFS: Goal reached!
- BFS: No path found!
- Search failed.

The search execution is wrapped in exception handling to prevent unexpected errors from terminating the application.

---

## 11. Running the Application

From the project root directory:

```powershell
python -m src.main
```

Make sure the project dependencies are installed:

```powershell
pip install -r requirements.txt
```

---

## 12. Current Implementation Status

### Implemented

- Pygame window initialization.
- Maze rendering.
- Pac-Man rendering.
- Goal rendering.
- Static ghost rendering.
- Algorithm selection buttons.
- BFS, DFS, UCS, and A* integration.
- Run Search functionality.
- Explored nodes visualization.
- Solution path visualization.
- Pac-Man path animation.
- Performance metrics display.
- Status messages.
- Mouse and keyboard event handling.
- Basic error handling.

### Planned Enhancements

The following features are proposed for future development and are not part of the current implementation:

- Pause and Resume controls.
- Restart animation control.
- Sound effects and sound toggle.
- Improved visual design and typography.
- Gradual exploration visualization.
- Player-controlled Pac-Man movement.
- Collectible pellets and scoring system.
- Dynamic ghosts with AI-based movement.
- Collision detection and lives system.
- Power pellets and ghost behavior modes.
- AI Game Mode and algorithm comparison.

---

## 13. Integration Notes for the Team

The UI depends on three main project components:

1. **Algorithms Module:** Provides the search functions.
2. **Maze Module:** Provides the Maze object and grid representation.
3. **Metrics Module:** Provides performance evaluation.

### Expected Search Algorithm Interface

The UI expects each search algorithm to receive a Maze object and return:

```python
path, explored
```

Both results should contain maze positions represented as:

```python
(row, column)
```

### Important Integration Considerations

- Avoid changing the search algorithm return format without coordinating with the UI developer.
- The Maze object must expose the grid, start, and goal information expected by the algorithms.
- The metrics function should remain compatible with the selected algorithm and Maze object.
- Any changes to the maze dimensions or cell positions should be reflected in the UI configuration.

---

## 14. Module Responsibility

The UI Module is responsible for visual presentation, user interaction, and animation.

It does not implement the search algorithms themselves. Instead, it integrates and visualizes the work produced by the Algorithms, Maze, and Metrics modules.

This separation keeps the project modular and makes future integration and development easier.

**Developed by:** Basmala Hussein  
**Role:** UI Development & Search Algorithm Integration  
**Project:** Pac-Man AI Maze Solver  

Kind Regards,  
**Basmala Hussein**