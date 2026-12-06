import time
import pygame

from src.algorithms import bfs, dfs, ucs, astar
from src.maze.maze import Maze
from src.game.renderer import MAZE as GAME_MAZE


# ================= COLORS =================

BACKGROUND = (18, 22, 35)
PANEL = (29, 35, 52)
WALL = (48, 91, 160)
PATH_COLOR = (225, 231, 240)

EXPLORED_COLOR = (100, 160, 235)
SOLUTION_COLOR = (255, 210, 40)
PACMAN_COLOR = (255, 210, 40)
START_COLOR = (70, 210, 140)
GOAL_COLOR = (255, 120, 190)

WHITE = (245, 247, 250)
MUTED = (160, 170, 190)
ACCENT = (80, 145, 255)


# ================= MAZE =================

START = (1, 1)
GOAL = (11, 13)

maze = Maze(
    grid=GAME_MAZE,
    start=START,
    goal=GOAL
)


# ================= ALGORITHMS =================

ALGORITHMS = {
    "BFS": bfs,
    "DFS": dfs,
    "UCS": ucs,
    "A*": astar
}

ALGORITHM_KEYS = {
    pygame.K_1: "BFS",
    pygame.K_2: "DFS",
    pygame.K_3: "UCS",
    pygame.K_4: "A*"
}


# ================= VISUALIZER =================

class SearchVisualizer:

    def __init__(self):
        pygame.init()

        self.cell_size = 34
        self.maze_x = 35
        self.maze_y = 135

        self.rows = maze.get_rows()
        self.cols = maze.get_cols()

        self.width = 1150
        self.height = 760

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption(
            "AI Maze Solver - Search Visualization"
        )

        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont(
            "arial", 30, bold=True
        )
        self.font = pygame.font.SysFont(
            "arial", 20, bold=True
        )
        self.small_font = pygame.font.SysFont(
            "arial", 16
        )

        self.selected_algorithm = "BFS"

        # Search results
        self.path = []
        self.explored = []

        # Animation state
        self.explored_index = 0
        self.path_index = 0
        self.animation_phase = "idle"

        # Animation speed in milliseconds
        self.exploration_delay = 35
        self.path_delay = 120
        self.last_step_time = 0

        # Metrics
        self.execution_time = 0
        self.animation_time = 0
        self.search_start_time = 0

        self.message = "Choose an algorithm and press ENTER"

        # Results from comparing all algorithms
        self.comparison_results = []
        self.best_result = None

    # ================= TEXT =================

    def draw_text(
        self,
        text,
        font,
        color,
        x,
        y
    ):
        surface = font.render(str(text), True, color)
        self.screen.blit(surface, (x, y))

    # ================= MAZE =================

    def draw_maze(self):
        grid = maze.get_grid()

        explored_visible = set(
            self.explored[:self.explored_index]
        )

        path_visible = set(
            self.path[:self.path_index + 1]
        )

        for row in range(self.rows):
            for col in range(self.cols):

                position = (row, col)

                x = self.maze_x + col * self.cell_size
                y = self.maze_y + row * self.cell_size

                # Base cell color
                if grid[row][col] == Maze.WALL:
                    color = WALL
                else:
                    color = PATH_COLOR

                # Show explored cells gradually
                if position in explored_visible:
                    color = EXPLORED_COLOR

                # Show the final path gradually
                if position in path_visible:
                    color = SOLUTION_COLOR

                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        x,
                        y,
                        self.cell_size,
                        self.cell_size
                    )
                )

                pygame.draw.rect(
                    self.screen,
                    BACKGROUND,
                    (
                        x,
                        y,
                        self.cell_size,
                        self.cell_size
                    ),
                    1
                )

        self.draw_start()
        self.draw_goal()
        self.draw_pacman()

    # ================= START =================

    def draw_start(self):
        row, col = START

        center_x = (
            self.maze_x
            + col * self.cell_size
            + self.cell_size // 2
        )

        center_y = (
            self.maze_y
            + row * self.cell_size
            + self.cell_size // 2
        )

        pygame.draw.circle(
            self.screen,
            START_COLOR,
            (center_x, center_y),
            self.cell_size // 2 - 5
        )

    # ================= GOAL =================

    def draw_goal(self):
        row, col = GOAL

        center_x = (
            self.maze_x
            + col * self.cell_size
            + self.cell_size // 2
        )

        center_y = (
            self.maze_y
            + row * self.cell_size
            + self.cell_size // 2
        )

        pygame.draw.circle(
            self.screen,
            GOAL_COLOR,
            (center_x, center_y),
            self.cell_size // 2 - 5
        )

    # ================= PAC-MAN =================

    def draw_pacman(self):
        if not self.path:
            return

        # During exploration, keep Pac-Man at the start.
        # During path animation, move him along the path.
        if self.animation_phase == "path":
            position = self.path[self.path_index]
        elif self.animation_phase == "done":
            position = self.path[-1]
        else:
            position = START

        row, col = position

        center_x = (
            self.maze_x
            + col * self.cell_size
            + self.cell_size // 2
        )

        center_y = (
            self.maze_y
            + row * self.cell_size
            + self.cell_size // 2
        )

        pygame.draw.circle(
            self.screen,
            PACMAN_COLOR,
            (center_x, center_y),
            self.cell_size // 2 - 5
        )

        # Pac-Man mouth
        pygame.draw.polygon(
            self.screen,
            BACKGROUND,
            [
                (center_x, center_y),
                (center_x + 12, center_y - 8),
                (center_x + 12, center_y + 8)
            ]
        )

    # ================= LIVE METRICS =================

    def draw_metrics(self):
        panel_x = 600
        panel_y = 125

        pygame.draw.rect(
            self.screen,
            PANEL,
            (panel_x, panel_y, 520, 250),
            border_radius=12
        )

        self.draw_text(
            "SEARCH METRICS",
            self.font,
            WHITE,
            panel_x + 20,
            panel_y + 18
        )

        total_explored = len(self.explored)

        if self.animation_phase == "explore":
            visible_explored = min(
                self.explored_index,
                total_explored
            )
        else:
            visible_explored = total_explored

        path_length = (
            len(self.path) - 1
            if self.path
            else 0
        )

        if self.animation_phase in ("explore", "path"):
            elapsed_ms = (
                pygame.time.get_ticks()
                - self.search_start_time
            )
        else:
            elapsed_ms = self.animation_time

        self.draw_text(
            f"Algorithm: {self.selected_algorithm}",
            self.small_font,
            WHITE,
            panel_x + 20,
            panel_y + 60
        )

        self.draw_text(
            f"Search time: {self.execution_time:.3f} ms",
            self.small_font,
            MUTED,
            panel_x + 20,
            panel_y + 90
        )

        self.draw_text(
            f"Animation time: {elapsed_ms / 1000:.2f} s",
            self.small_font,
            MUTED,
            panel_x + 20,
            panel_y + 120
        )

        self.draw_text(
            f"Explored cells: {visible_explored} / {total_explored}",
            self.small_font,
            MUTED,
            panel_x + 20,
            panel_y + 150
        )

        self.draw_text(
            f"Path length: {path_length}",
            self.small_font,
            MUTED,
            panel_x + 20,
            panel_y + 180
        )

        self.draw_text(
            f"Status: {self.message}",
            self.small_font,
            WHITE,
            panel_x + 20,
            panel_y + 215
        )

    # ================= COMPARISON TABLE =================

    def draw_comparison(self):
        panel_x = 600
        panel_y = 395

        pygame.draw.rect(
            self.screen,
            PANEL,
            (panel_x, panel_y, 520, 340),
            border_radius=12
        )

        self.draw_text(
            "ALGORITHM COMPARISON",
            self.font,
            WHITE,
            panel_x + 20,
            panel_y + 18
        )

        self.draw_text(
            "Press C to compare all algorithms",
            self.small_font,
            MUTED,
            panel_x + 20,
            panel_y + 48
        )

        headers = ["Algorithm", "Time (ms)", "Explored", "Path"]
        header_x = [
            panel_x + 20,
            panel_x + 145,
            panel_x + 265,
            panel_x + 385
        ]

        for index, header in enumerate(headers):
            self.draw_text(
                header,
                self.small_font,
                ACCENT,
                header_x[index],
                panel_y + 95
            )

        for row_index, result in enumerate(self.comparison_results):
            y = panel_y + 130 + row_index * 35

            values = [
                result["algorithm"],
                f'{result["time"]:.3f}',
                result["explored"],
                result["path_length"]
            ]

            for index, value in enumerate(values):
                self.draw_text(
                    value,
                    self.small_font,
                    WHITE,
                    header_x[index],
                    y
                )

        # Display the best algorithm and the reason
        if self.best_result:
            self.draw_text(
                f"Best Algorithm: {self.best_result['algorithm']}",
                self.font,
                START_COLOR,
                panel_x + 20,
                panel_y + 270
            )

            if self.best_result["algorithm"] != "None":
                self.draw_text(
                    "Why: Shortest path; fastest among equal-length paths",
                    self.small_font,
                    WHITE,
                    panel_x + 20,
                    panel_y + 300
                )

                self.draw_text(
                    f"Search: {self.best_result['time']:.3f} ms | "
                    f"Explored: {self.best_result['explored']} cells",
                    self.small_font,
                    MUTED,
                    panel_x + 20,
                    panel_y + 320
                )
            else:
                self.draw_text(
                    self.best_result["reason"],
                    self.small_font,
                    MUTED,
                    panel_x + 20,
                    panel_y + 300
                )

        if not self.comparison_results:
            self.draw_text(
                "No comparison results yet",
                self.small_font,
                MUTED,
                panel_x + 20,
                panel_y + 150
            )

    # ================= DRAW SCREEN =================

    def draw(self):
        self.screen.fill(BACKGROUND)

        self.draw_text(
            "AI MAZE SOLVER",
            self.title_font,
            WHITE,
            35,
            25
        )

        self.draw_text(
            "1: BFS    2: DFS    3: UCS    4: A*",
            self.small_font,
            WHITE,
            35,
            75
        )

        self.draw_text(
            "ENTER: Run    C: Compare    R: Reset    ESC: Exit",
            self.small_font,
            MUTED,
            35,
            100
        )

        self.draw_maze()
        self.draw_metrics()
        self.draw_comparison()

        pygame.display.flip()

    # ================= RUN SELECTED SEARCH =================

    def run_search(self):
        algorithm = ALGORITHMS[self.selected_algorithm]

        start_time = time.perf_counter()
        path, explored = algorithm(maze)
        end_time = time.perf_counter()

        self.execution_time = (end_time - start_time) * 1000

        self.path = path or []
        self.explored = explored or []

        self.explored_index = 0
        self.path_index = 0

        self.search_start_time = pygame.time.get_ticks()
        self.animation_time = 0
        self.last_step_time = pygame.time.get_ticks()

        if self.path:
            self.animation_phase = "explore"
            self.message = "Exploring the maze..."
        else:
            self.animation_phase = "done"
            self.message = "No path found."

    # ================= COMPARE ALGORITHMS =================

    def compare_algorithms(self):
        self.comparison_results = []
        self.best_result = None

        for name, algorithm in ALGORITHMS.items():
            start_time = time.perf_counter()
            path, explored = algorithm(maze)
            end_time = time.perf_counter()

            execution_time = (end_time - start_time) * 1000

            path = path or []
            explored = explored or []

            path_length = len(path) - 1 if path else 0

            self.comparison_results.append({
                "algorithm": name,
                "time": execution_time,
                "explored": len(explored),
                "path_length": path_length,
                "found": bool(path)
            })

        # Only compare algorithms that found a path
        successful_results = [
            result for result in self.comparison_results
            if result["found"]
        ]

        if not successful_results:
            self.best_result = {
                "algorithm": "None",
                "reason": "No algorithm found a path."
            }
        else:
            # Choose by:
            # 1. Shortest path
            # 2. Fastest search time
            # 3. Fewest explored cells
            best = min(
                successful_results,
                key=lambda result: (
                    result["path_length"],
                    result["time"],
                    result["explored"]
                )
            )

            self.best_result = {
                "algorithm": best["algorithm"],
                "path_length": best["path_length"],
                "time": best["time"],
                "explored": best["explored"]
            }

        self.message = "Comparison completed."

    # ================= ANIMATION UPDATE =================

    def update_animation(self):
        if self.animation_phase not in ("explore", "path"):
            return

        current_time = pygame.time.get_ticks()

        if self.animation_phase == "explore":
            delay = self.exploration_delay
        else:
            delay = self.path_delay

        if current_time - self.last_step_time < delay:
            return

        self.last_step_time = current_time

        # Animate explored cells first
        if self.animation_phase == "explore":
            if self.explored_index < len(self.explored):
                self.explored_index += 1
            else:
                self.animation_phase = "path"
                self.path_index = 0
                self.message = "Found the path! Moving to the goal..."

        # Then animate Pac-Man along the final path
        elif self.animation_phase == "path":
            if self.path_index < len(self.path) - 1:
                self.path_index += 1
            else:
                self.animation_phase = "done"
                self.animation_time = (
                    pygame.time.get_ticks()
                    - self.search_start_time
                )
                self.message = "Goal reached!"

    # ================= RESET =================

    def reset(self):
        self.path = []
        self.explored = []

        self.explored_index = 0
        self.path_index = 0
        self.animation_phase = "idle"

        self.execution_time = 0
        self.animation_time = 0
        self.search_start_time = 0

        self.comparison_results = []
        self.best_result = None

        self.message = "Choose an algorithm and press ENTER"

    # ================= MAIN LOOP =================

    def run(self):
        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

                    elif event.key in ALGORITHM_KEYS:
                        self.selected_algorithm = ALGORITHM_KEYS[event.key]
                        self.reset()

                    elif event.key == pygame.K_RETURN:
                        self.run_search()

                    elif event.key == pygame.K_c:
                        self.compare_algorithms()

                    elif event.key == pygame.K_r:
                        self.reset()

            self.update_animation()
            self.draw()
            self.clock.tick(60)

        pygame.quit()


# ================= MAIN =================

if __name__ == "__main__":
    visualizer = SearchVisualizer()
    visualizer.run()
