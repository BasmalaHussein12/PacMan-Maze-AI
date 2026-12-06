import pygame
import time

from src.algorithms import bfs, dfs, ucs, astar
from src.maze.maze_generator import generate_maze


# ================= COLORS =================

BACKGROUND = (18, 22, 35)
WALL = (48, 91, 160)
PATH_COLOR = (225, 231, 240)

EXPLORED_COLOR = (120, 170, 230)
SOLUTION_COLOR = (100, 210, 160)

PACMAN_COLOR = (255, 210, 40)
GOAL_COLOR = (70, 210, 140)

WHITE = (245, 247, 250)
MUTED = (160, 170, 190)


# ================= ALGORITHMS =================

ALGORITHMS = {
    "1": ("BFS", bfs),
    "2": ("DFS", dfs),
    "3": ("UCS", ucs),
    "4": ("A*", astar)
}


# ================= VISUALIZATION =================

class MazeVisualization:

    def __init__(self):

        pygame.init()

        self.cell_size = 35

        self.maze = generate_maze(15, 15)

        self.rows = self.maze.get_rows()
        self.cols = self.maze.get_cols()

        self.maze_x = 30
        self.maze_y = 100

        self.width = self.cols * self.cell_size + 60
        self.height = self.rows * self.cell_size + 300

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption(
            "AI Maze Solver - Visualization"
        )

        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont(
            "arial", 26, bold=True
        )

        self.font = pygame.font.SysFont(
            "arial", 19, bold=True
        )

        self.small_font = pygame.font.SysFont(
            "arial", 16
        )

        # Selected algorithm

        self.algorithm_name = "BFS"
        self.algorithm = bfs

        # Search results

        self.path = []
        self.explored = []

        # Animation

        self.explored_index = 0
        self.path_index = 0

        self.animation_timer = 0
        self.animation_delay = 80

        self.phase = "idle"

        self.paused = False

        # Performance

        self.execution_time = 0
        self.nodes_explored = 0
        self.path_length = None
        self.path_cost = None

        self.message = (
            "Press 1, 2, 3, or 4 to select an algorithm"
        )

    # ================= TEXT =================

    def draw_text(
        self, text, font, color, x, y
    ):

        surface = font.render(
            str(text), True, color
        )

        self.screen.blit(surface, (x, y))

    # ================= CELL POSITION =================

    def get_cell_center(self, position):

        row, col = position

        x = (
            self.maze_x
            + col * self.cell_size
            + self.cell_size // 2
        )

        y = (
            self.maze_y
            + row * self.cell_size
            + self.cell_size // 2
        )

        return x, y

    # ================= RUN SEARCH =================

    def run_search(self):

        # Reset previous results

        self.path = []
        self.explored = []

        self.explored_index = 0
        self.path_index = 0

        self.animation_timer = 0

        self.execution_time = 0
        self.nodes_explored = 0

        self.path_length = None
        self.path_cost = None

        self.paused = False

        self.message = (
            f"Running {self.algorithm_name}..."
        )

        # Measure only the algorithm execution time

        start_time = time.perf_counter()

        self.path, self.explored = self.algorithm(
            self.maze
        )

        end_time = time.perf_counter()

        self.execution_time = end_time - start_time

        # Calculate metrics from existing results

        self.nodes_explored = len(self.explored)

        if self.path:

            self.path_length = len(self.path) - 1

            self.path_cost = self.path_length

            self.phase = "exploring"

            self.message = (
                f"{self.algorithm_name}: Searching..."
            )

        else:

            self.phase = "finished"

            self.message = (
                f"{self.algorithm_name}: No path found!"
            )

    # ================= RESET =================

    def reset(self):

        self.path = []
        self.explored = []

        self.explored_index = 0
        self.path_index = 0

        self.animation_timer = 0

        self.execution_time = 0
        self.nodes_explored = 0

        self.path_length = None
        self.path_cost = None

        self.phase = "idle"
        self.paused = False

        self.message = "Press ENTER to run the search"

    # ================= UPDATE ANIMATION =================

    def update_animation(self, delta_time):

        if self.paused:
            return

        if self.phase not in ("exploring", "path"):
            return

        self.animation_timer += delta_time

        if self.animation_timer < self.animation_delay:
            return

        self.animation_timer = 0

        # Show explored cells one by one

        if self.phase == "exploring":

            if self.explored_index < len(self.explored):

                self.explored_index += 1

            else:

                self.phase = "path"

                self.message = (
                    f"{self.algorithm_name}: Drawing final path..."
                )

        # Show the final path

        elif self.phase == "path":

            if self.path_index < len(self.path):

                self.path_index += 1

            else:

                self.phase = "finished"

                self.message = (
                    f"{self.algorithm_name}: Goal reached!"
                )

    # ================= DRAW MAZE =================

    def draw_maze(self):

        grid = self.maze.get_grid()

        # Draw the original maze

        for row in range(self.rows):

            for col in range(self.cols):

                position = (row, col)

                x = (
                    self.maze_x
                    + col * self.cell_size
                )

                y = (
                    self.maze_y
                    + row * self.cell_size
                )

                cell = grid[row][col]

                color = (
                    WALL
                    if cell == 1
                    else PATH_COLOR
                )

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

        # Draw explored cells

        for position in self.explored[:self.explored_index]:

            if position in (
                self.maze.get_start(),
                self.maze.get_goal()
            ):
                continue

            self.draw_cell(
                position,
                EXPLORED_COLOR
            )

        # Draw final path

        for position in self.path[:self.path_index]:

            if position in (
                self.maze.get_start(),
                self.maze.get_goal()
            ):
                continue

            self.draw_cell(
                position,
                SOLUTION_COLOR
            )

        # Draw start and goal

        self.draw_start()

        self.draw_goal()

        # Draw Pac-Man

        if self.phase in ("path", "finished") and self.path:

            if self.path_index > 0:

                index = min(
                    self.path_index - 1,
                    len(self.path) - 1
                )

                self.draw_pacman(
                    self.path[index]
                )

    # ================= DRAW CELL =================

    def draw_cell(self, position, color):

        row, col = position

        x = (
            self.maze_x
            + col * self.cell_size
        )

        y = (
            self.maze_y
            + row * self.cell_size
        )

        pygame.draw.rect(
            self.screen,
            color,
            (
                x + 4,
                y + 4,
                self.cell_size - 8,
                self.cell_size - 8
            ),
            border_radius=5
        )

    # ================= START =================

    def draw_start(self):

        center = self.get_cell_center(
            self.maze.get_start()
        )

        pygame.draw.circle(
            self.screen,
            PACMAN_COLOR,
            center,
            self.cell_size // 2 - 4
        )

    # ================= GOAL =================

    def draw_goal(self):

        center = self.get_cell_center(
            self.maze.get_goal()
        )

        pygame.draw.circle(
            self.screen,
            GOAL_COLOR,
            center,
            self.cell_size // 2 - 4
        )

    # ================= PAC-MAN =================

    def draw_pacman(self, position):

        center = self.get_cell_center(position)

        pygame.draw.circle(
            self.screen,
            PACMAN_COLOR,
            center,
            self.cell_size // 2 - 4
        )

    # ================= METRICS =================

    def draw_metrics(self):

        y = self.maze_y + self.rows * self.cell_size + 20

        self.draw_text(
            f"Algorithm: {self.algorithm_name}",
            self.font,
            WHITE,
            30,
            y
        )

        self.draw_text(
            f"Time: {self.execution_time * 1000:.3f} ms",
            self.small_font,
            WHITE,
            30,
            y + 35
        )

        self.draw_text(
            f"Explored: {self.nodes_explored}",
            self.small_font,
            WHITE,
            30,
            y + 60
        )

        self.draw_text(
            f"Path length: {self.path_length}",
            self.small_font,
            WHITE,
            30,
            y + 85
        )

        self.draw_text(
            f"Path cost: {self.path_cost}",
            self.small_font,
            WHITE,
            30,
            y + 110
        )

    # ================= INTERFACE =================

    def draw_interface(self):

        self.screen.fill(BACKGROUND)

        self.draw_text(
            "AI MAZE SOLVER",
            self.title_font,
            WHITE,
            30,
            25
        )

        self.draw_text(
            "1: BFS    2: DFS    3: UCS    4: A*",
            self.small_font,
            WHITE,
            30,
            65
        )

        self.draw_maze()

        self.draw_metrics()

        self.draw_text(
            self.message,
            self.small_font,
            MUTED,
            30,
            self.height - 45
        )

        pygame.display.flip()

    # ================= EVENTS =================

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    return False

                # Select algorithm

                if event.unicode in ALGORITHMS:

                    self.algorithm_name, self.algorithm = (
                        ALGORITHMS[event.unicode]
                    )

                    self.reset()

                    self.message = (
                        f"{self.algorithm_name} selected. "
                        "Press ENTER to run."
                    )

                # Run search

                elif event.key == pygame.K_RETURN:

                    self.run_search()

                # Pause / Resume

                elif event.key == pygame.K_SPACE:

                    if self.phase in ("exploring", "path"):

                        self.paused = not self.paused

                        self.message = (
                            "Paused"
                            if self.paused
                            else "Resumed"
                        )

                # Restart animation

                elif event.key == pygame.K_r:

                    if self.path:

                        self.explored_index = 0
                        self.path_index = 0

                        self.animation_timer = 0

                        self.phase = "exploring"
                        self.paused = False

                        self.message = "Restarting animation..."

        return True

    # ================= MAIN LOOP =================

    def run(self):

        running = True

        while running:

            delta_time = self.clock.tick(60)

            running = self.handle_events()

            self.update_animation(delta_time)

            self.draw_interface()

        pygame.quit()


# ================= START =================

if __name__ == "__main__":

    app = MazeVisualization()

    app.run()
