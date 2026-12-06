
import pygame

from src.algorithms import bfs, dfs, ucs, astar
from src.maze import Maze
from src.metrics import calculate_metrics


# ================= COLORS =================

BACKGROUND = (18, 22, 35)
PANEL = (29, 35, 52)
WALL = (48, 91, 160)
PATH_COLOR = (225, 231, 240)

PACMAN_COLOR = (255, 210, 40)
GOAL_COLOR = (70, 210, 140)

WHITE = (245, 247, 250)
MUTED = (160, 170, 190)
ACCENT = (80, 145, 255)

EXPLORED_COLOR = (120, 170, 230)
SOLUTION_COLOR = (100, 210, 160)

PAUSE_COLOR = (235, 170, 65)
RESTART_COLOR = (90, 170, 220)


# ================= MAZE =================
# 0 = Path
# 1 = Wall

MAZE = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]


# ================= GAME INTERFACE =================

class PacManInterface:

    def __init__(self):

        pygame.init()

        self.width = 1100
        self.height = 760

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption("Pac-Man | AI Maze Solver")

        self.clock = pygame.time.Clock()

        # Fonts

        self.title_font = pygame.font.SysFont(
            "arial", 34, bold=True
        )

        self.font = pygame.font.SysFont(
            "arial", 22, bold=True
        )

        self.small_font = pygame.font.SysFont(
            "arial", 17
        )

        self.metrics_font = pygame.font.SysFont(
            "arial", 15
        )

        # Maze dimensions

        self.cell_size = 36

        self.maze_x = 45
        self.maze_y = 165

        # Start and goal

        self.start = (1, 1)
        self.goal = (11, 13)

        self.maze = Maze(
            grid=[row[:] for row in MAZE],
            start=self.start,
            goal=self.goal
        )

        # Available algorithms

        self.algorithms = ["BFS", "DFS", "UCS", "A*"]

        self.algorithm_functions = {
            "BFS": bfs,
            "DFS": dfs,
            "UCS": ucs,
            "A*": astar
        }

        self.selected_algorithm = "BFS"

        # Buttons

        self.run_button = pygame.Rect(
            730, 445, 280, 55
        )

        self.pause_button = pygame.Rect(
            730, 520, 130, 45
        )

        self.restart_button = pygame.Rect(
            880, 520, 130, 45
        )

        # Search results

        self.path = []
        self.explored = []
        self.metrics = None

        # Pac-Man animation

        self.pacman_position = self.start

        self.animation_index = 0
        self.animation_timer = 0
        self.animation_delay = 130

        self.paused = False

        # Status

        self.message = (
            "Select an algorithm, then press Run Search"
        )

        # Ghosts: row, column, color

        self.ghosts = [
            (1, 13, (255, 70, 85)),
            (5, 1, (255, 120, 190)),
            (9, 11, (70, 210, 255))
        ]

    # ================= TEXT =================

    def draw_text(self, text, font, color, x, y):

        surface = font.render(
            str(text), True, color
        )

        self.screen.blit(surface, (x, y))

    # ================= CELL POSITION =================

    def get_cell_center(self, position):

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

        return center_x, center_y

    # ================= RESET SEARCH =================

    def reset_search_state(self, message=None):

        self.path = []
        self.explored = []
        self.metrics = None

        self.pacman_position = self.start

        self.animation_index = 0
        self.animation_timer = 0

        self.paused = False

        if message is not None:
            self.message = message

    # ================= RESTART ANIMATION =================

    def restart_animation(self):

        if not self.path:
            self.message = "Run a search before restarting!"
            return

        self.pacman_position = self.start

        self.animation_index = 0
        self.animation_timer = 0

        self.paused = False

        self.message = (
            f"{self.selected_algorithm}: Restarting animation..."
        )

    # ================= PAUSE / RESUME =================

    def toggle_pause(self):

        if not self.path:
            self.message = "Run a search first!"
            return

        # Do not pause if Pac-Man already reached the goal

        if self.animation_index >= len(self.path) - 1:
            self.message = "Pac-Man has already reached the goal!"
            return

        self.paused = not self.paused

        if self.paused:
            self.message = "Animation paused. Press SPACE to resume."
        else:
            self.message = "Animation resumed..."

    # ================= SEARCH VISUALIZATION =================

    def draw_search_results(self):

        # Draw explored cells

        for row, col in self.explored:

            if (row, col) in (self.start, self.goal):
                continue

            x = self.maze_x + col * self.cell_size
            y = self.maze_y + row * self.cell_size

            pygame.draw.rect(
                self.screen,
                EXPLORED_COLOR,
                (
                    x + 4,
                    y + 4,
                    self.cell_size - 8,
                    self.cell_size - 8
                ),
                border_radius=5
            )

        # Draw final path on top

        for row, col in self.path:

            if (row, col) in (self.start, self.goal):
                continue

            x = self.maze_x + col * self.cell_size
            y = self.maze_y + row * self.cell_size

            pygame.draw.rect(
                self.screen,
                SOLUTION_COLOR,
                (
                    x + 7,
                    y + 7,
                    self.cell_size - 14,
                    self.cell_size - 14
                ),
                border_radius=5
            )

    # ================= MAZE =================

    def draw_maze(self):

        for row_index, row in enumerate(MAZE):

            for col_index, cell in enumerate(row):

                x = (
                    self.maze_x
                    + col_index * self.cell_size
                )

                y = (
                    self.maze_y
                    + row_index * self.cell_size
                )

                color = WALL if cell == 1 else PATH_COLOR

                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        x,
                        y,
                        self.cell_size,
                        self.cell_size
                    ),
                    border_radius=5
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

        self.draw_search_results()

        self.draw_goal()
        self.draw_ghosts()
        self.draw_start()

    # ================= PAC-MAN =================

    def draw_start(self):

        center_x, center_y = self.get_cell_center(
            self.pacman_position
        )

        pygame.draw.circle(
            self.screen,
            PACMAN_COLOR,
            (center_x, center_y),
            self.cell_size // 2 - 3
        )

        # Pac-Man mouth

        pygame.draw.polygon(
            self.screen,
            BACKGROUND,
            [
                (center_x, center_y),
                (center_x + 15, center_y - 10),
                (center_x + 15, center_y + 10)
            ]
        )

    # ================= GOAL =================

    def draw_goal(self):

        center_x, center_y = self.get_cell_center(
            self.goal
        )

        pygame.draw.circle(
            self.screen,
            GOAL_COLOR,
            (center_x, center_y),
            self.cell_size // 2 - 5
        )

    # ================= GHOSTS =================

    def draw_ghosts(self):

        for row, col, color in self.ghosts:

            center_x, center_y = self.get_cell_center(
                (row, col)
            )

            radius = self.cell_size // 2 - 3

            pygame.draw.circle(
                self.screen,
                color,
                (center_x, center_y - 2),
                radius
            )

            pygame.draw.rect(
                self.screen,
                color,
                (
                    center_x - radius,
                    center_y - 2,
                    radius * 2,
                    radius + 5
                )
            )

            for i in range(3):

                x = center_x - radius + i * radius

                pygame.draw.circle(
                    self.screen,
                    color,
                    (x, center_y + radius),
                    6
                )

            # White eyes

            pygame.draw.circle(
                self.screen,
                WHITE,
                (center_x - 6, center_y - 3),
                5
            )

            pygame.draw.circle(
                self.screen,
                WHITE,
                (center_x + 6, center_y - 3),
                5
            )

            # Blue pupils

            pygame.draw.circle(
                self.screen,
                (30, 55, 110),
                (center_x - 5, center_y - 2),
                2
            )

            pygame.draw.circle(
                self.screen,
                (30, 55, 110),
                (center_x + 7, center_y - 2),
                2
            )

    # ================= ALGORITHM BUTTONS =================

    def draw_algorithm_buttons(self):

        self.draw_text(
            "SEARCH ALGORITHM",
            self.font,
            WHITE,
            730,
            185
        )

        for index, algorithm in enumerate(self.algorithms):

            x = 730 + (index % 2) * 145
            y = 230 + (index // 2) * 65

            rect = pygame.Rect(
                x, y, 130, 48
            )

            color = (
                ACCENT
                if algorithm == self.selected_algorithm
                else PANEL
            )

            pygame.draw.rect(
                self.screen,
                color,
                rect,
                border_radius=9
            )

            label = self.font.render(
                algorithm,
                True,
                WHITE
            )

            self.screen.blit(
                label,
                label.get_rect(center=rect.center)
            )

    # ================= RUN BUTTON =================

    def draw_run_button(self):

        pygame.draw.rect(
            self.screen,
            GOAL_COLOR,
            self.run_button,
            border_radius=10
        )

        label = self.font.render(
            "RUN SEARCH",
            True,
            BACKGROUND
        )

        self.screen.blit(
            label,
            label.get_rect(center=self.run_button.center)
        )

    # ================= PAUSE BUTTON =================

    def draw_pause_button(self):

        color = (
            PAUSE_COLOR
            if not self.paused
            else GOAL_COLOR
        )

        pygame.draw.rect(
            self.screen,
            color,
            self.pause_button,
            border_radius=9
        )

        button_text = (
            "RESUME"
            if self.paused
            else "PAUSE"
        )

        label = self.small_font.render(
            button_text,
            True,
            BACKGROUND
        )

        self.screen.blit(
            label,
            label.get_rect(center=self.pause_button.center)
        )

    # ================= RESTART BUTTON =================

    def draw_restart_button(self):

        pygame.draw.rect(
            self.screen,
            RESTART_COLOR,
            self.restart_button,
            border_radius=9
        )

        label = self.small_font.render(
            "RESTART",
            True,
            BACKGROUND
        )

        self.screen.blit(
            label,
            label.get_rect(center=self.restart_button.center)
        )

    # ================= METRICS =================

    def draw_metrics(self):

        if not self.metrics:
            return

        execution_time = self.metrics.get(
            "execution_time", 0
        )

        nodes_explored = self.metrics.get(
            "nodes_explored", 0
        )

        path_length = self.metrics.get(
            "path_length"
        )

        path_cost = self.metrics.get(
            "path_cost"
        )

        self.draw_text(
            f"Time: {execution_time * 1000:.3f} ms",
            self.metrics_font,
            WHITE,
            730,
            665
        )

        self.draw_text(
            f"Explored: {nodes_explored}",
            self.metrics_font,
            WHITE,
            870,
            665
        )

        self.draw_text(
            f"Path length: {path_length}",
            self.metrics_font,
            WHITE,
            730,
            690
        )

        self.draw_text(
            f"Path cost: {path_cost}",
            self.metrics_font,
            WHITE,
            870,
            690
        )

    # ================= MAIN INTERFACE =================

    def draw_interface(self):

        self.screen.fill(BACKGROUND)

        # Header

        self.draw_text(
            "PAC-MAN",
            self.title_font,
            PACMAN_COLOR,
            45,
            35
        )

        self.draw_text(
            "AI MAZE SOLVER",
            self.font,
            WHITE,
            45,
            85
        )

        self.draw_text(
            "Find the shortest path using AI search algorithms",
            self.small_font,
            MUTED,
            45,
            125
        )

        # Maze panel

        pygame.draw.rect(
            self.screen,
            PANEL,
            (25, 150, 620, 500),
            border_radius=15
        )

        self.draw_maze()

        # Control panel

        pygame.draw.rect(
            self.screen,
            PANEL,
            (690, 150, 350, 570),
            border_radius=15
        )

        self.draw_algorithm_buttons()

        self.draw_run_button()
        self.draw_pause_button()
        self.draw_restart_button()

        # Status

        self.draw_text(
            "STATUS",
            self.font,
            WHITE,
            730,
            585
        )

        self.draw_text(
            self.message,
            self.metrics_font,
            MUTED,
            730,
            615
        )

        self.draw_metrics()

        pygame.display.flip()

    # ================= RUN SEARCH =================

    def run_search(self):

        self.reset_search_state(
            f"Running {self.selected_algorithm}..."
        )

        try:

            algorithm = self.algorithm_functions[
                self.selected_algorithm
            ]

            # Execute the selected algorithm

            self.path, self.explored = algorithm(
                self.maze
            )

            # Calculate performance metrics

            try:

                self.metrics = calculate_metrics(
                    algorithm,
                    self.maze
                )

            except Exception as error:

                self.metrics = None

                print("Metrics error:", error)

            # Check whether a path was found

            if self.path:

                self.message = (
                    f"{self.selected_algorithm}: Path found! "
                    "Animating..."
                )

            else:

                self.pacman_position = self.start

                self.message = (
                    f"{self.selected_algorithm}: No path found!"
                )

        except Exception as error:

            self.reset_search_state(
                f"Search failed: {error}"
            )

            print("Search error:", error)

    # ================= ANIMATE PAC-MAN =================

    def update_animation(self, delta_time):

        if not self.path:
            return

        if self.paused:
            return

        if self.animation_index >= len(self.path) - 1:
            return

        self.animation_timer += delta_time

        if self.animation_timer >= self.animation_delay:

            self.animation_timer = 0

            self.animation_index += 1

            self.pacman_position = self.path[
                self.animation_index
            ]

            if self.animation_index == len(self.path) - 1:

                self.paused = False

                self.message = (
                    f"{self.selected_algorithm}: Goal reached!"
                )

    # ================= MOUSE EVENTS =================

    def handle_click(self, position):

        # Algorithm selection

        for index, algorithm in enumerate(self.algorithms):

            x = 730 + (index % 2) * 145
            y = 230 + (index // 2) * 65

            rect = pygame.Rect(
                x, y, 130, 48
            )

            if rect.collidepoint(position):

                self.selected_algorithm = algorithm

                self.reset_search_state(
                    f"{algorithm} selected"
                )

                return

        # Run button

        if self.run_button.collidepoint(position):

            self.run_search()
            return

        # Pause / Resume button

        if self.pause_button.collidepoint(position):

            self.toggle_pause()
            return

        # Restart button

        if self.restart_button.collidepoint(position):

            self.restart_animation()
            return

    # ================= GAME LOOP =================

    def run(self):

        running = True

        while running:

            delta_time = self.clock.tick(60)

            for event in pygame.event.get():

                if event.type == pygame.QUIT:

                    running = False

                elif event.type == pygame.KEYDOWN:

                    # ESC: Exit

                    if event.key == pygame.K_ESCAPE:

                        running = False

                    # SPACE: Pause / Resume

                    elif event.key == pygame.K_SPACE:

                        self.toggle_pause()

                    # R: Restart animation

                    elif event.key == pygame.K_r:

                        self.restart_animation()

                elif event.type == pygame.MOUSEBUTTONDOWN:

                    if event.button == 1:

                        self.handle_click(event.pos)

            if running:

                self.update_animation(delta_time)

                self.draw_interface()

        pygame.quit()
