import time
import pygame

from src.algorithms import bfs, dfs, ucs, astar
from src.maze.maze import Maze
from src.game.renderer import MAZE as GAME_MAZE


# ================= COLORS =================

BACKGROUND = (18, 22, 35)
WALL = (48, 91, 160)
PATH_COLOR = (225, 231, 240)
EXPLORED_COLOR = (120, 180, 255)
SOLUTION_COLOR = (255, 210, 40)
START_COLOR = (255, 210, 40)
GOAL_COLOR = (70, 210, 140)
WHITE = (245, 247, 250)
MUTED = (160, 170, 190)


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


# ================= VISUALIZER =================

class SearchVisualizer:

    def __init__(self):
        pygame.init()

        self.cell_size = 36
        self.maze_x = 35
        self.maze_y = 125

        self.rows = maze.get_rows()
        self.cols = maze.get_cols()

        self.width = self.maze_x * 2 + self.cols * self.cell_size
        self.height = self.maze_y + self.rows * self.cell_size + 180

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption("AI Maze Solver - Visualization")

        self.clock = pygame.time.Clock()
        self.title_font = pygame.font.SysFont("arial", 30, bold=True)
        self.font = pygame.font.SysFont("arial", 20)
        self.small_font = pygame.font.SysFont("arial", 16)

        self.selected_algorithm = "BFS"

        self.path = []
        self.explored = []
        self.execution_time = 0
        self.message = "Press 1, 2, 3, or 4 to select an algorithm"

    def draw_text(self, text, font, color, x, y):
        surface = font.render(text, True, color)
        self.screen.blit(surface, (x, y))

    def draw_maze(self):
        grid = maze.get_grid()

        explored_set = set(self.explored)
        path_set = set(self.path)

        for row in range(self.rows):
            for col in range(self.cols):
                position = (row, col)

                x = self.maze_x + col * self.cell_size
                y = self.maze_y + row * self.cell_size

                if grid[row][col] == Maze.WALL:
                    color = WALL
                else:
                    color = PATH_COLOR

                if position in explored_set:
                    color = EXPLORED_COLOR

                if position in path_set:
                    color = SOLUTION_COLOR

                if position == START:
                    color = START_COLOR
                elif position == GOAL:
                    color = GOAL_COLOR

                pygame.draw.rect(
                    self.screen,
                    color,
                    (x, y, self.cell_size, self.cell_size)
                )

                pygame.draw.rect(
                    self.screen,
                    BACKGROUND,
                    (x, y, self.cell_size, self.cell_size),
                    1
                )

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
            self.font,
            WHITE,
            35,
            75
        )

        self.draw_maze()

        info_y = self.maze_y + self.rows * self.cell_size + 15

        self.draw_text(
            f"Algorithm: {self.selected_algorithm}",
            self.font,
            WHITE,
            35,
            info_y
        )

        self.draw_text(
            f"Time: {self.execution_time:.3f} ms",
            self.small_font,
            MUTED,
            35,
            info_y + 30
        )

        self.draw_text(
            f"Explored: {len(self.explored)}",
            self.small_font,
            MUTED,
            35,
            info_y + 55
        )

        path_length = len(self.path) - 1 if self.path else None

        self.draw_text(
            f"Path length: {path_length}",
            self.small_font,
            MUTED,
            35,
            info_y + 80
        )

        self.draw_text(
            self.message,
            self.small_font,
            MUTED,
            35,
            info_y + 105
        )

        pygame.display.flip()

    def run_search(self):
        algorithm = ALGORITHMS[self.selected_algorithm]

        start_time = time.perf_counter()
        path, explored = algorithm(maze)
        end_time = time.perf_counter()

        self.execution_time = (end_time - start_time) * 1000
        self.path = path or []
        self.explored = explored or []

        if self.path:
            self.message = "Search completed! Press R to reset."
        else:
            self.message = "No path found. Press R to reset."

    def reset(self):
        self.path = []
        self.explored = []
        self.execution_time = 0
        self.message = "Press Enter to run the selected algorithm"

    def run(self):
        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

                    elif event.key == pygame.K_1:
                        self.selected_algorithm = "BFS"
                        self.reset()

                    elif event.key == pygame.K_2:
                        self.selected_algorithm = "DFS"
                        self.reset()

                    elif event.key == pygame.K_3:
                        self.selected_algorithm = "UCS"
                        self.reset()

                    elif event.key == pygame.K_4:
                        self.selected_algorithm = "A*"
                        self.reset()

                    elif event.key == pygame.K_RETURN:
                        self.run_search()

                    elif event.key == pygame.K_r:
                        self.reset()

            self.draw()
            self.clock.tick(60)

        pygame.quit()


# ================= MAIN =================

if __name__ == "__main__":
    visualizer = SearchVisualizer()
    visualizer.run()
