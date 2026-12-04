
import pygame
import sys


# ================= COLORS =================

BACKGROUND = (18, 22, 35)
PANEL = (29, 35, 52)
WALL = (48, 91, 160)
PATH = (225, 231, 240)

PACMAN_COLOR = (255, 210, 40)
GOAL_COLOR = (70, 210, 140)

WHITE = (245, 247, 250)
MUTED = (160, 170, 190)
ACCENT = (80, 145, 255)


# ================= MAZE =================
# 0 = Path
# 1 = Wall

MAZE = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,1,0,0,0,0,0,1,0,0,0,1],
    [1,0,1,0,1,0,1,1,1,0,1,0,1,0,1],
    [1,0,1,0,0,0,0,0,1,0,0,0,1,0,1],
    [1,0,1,1,1,1,1,0,1,1,1,0,1,0,1],
    [1,0,0,0,0,0,1,0,0,0,1,0,0,0,1],
    [1,1,1,1,1,0,1,1,1,0,1,1,1,0,1],
    [1,0,0,0,1,0,0,0,1,0,0,0,1,0,1],
    [1,0,1,0,1,1,1,0,1,1,1,0,1,0,1],
    [1,0,1,0,0,0,0,0,0,0,0,0,1,0,1],
    [1,0,1,1,1,1,1,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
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

        self.title_font = pygame.font.SysFont(
            "arial", 34, bold=True
        )

        self.font = pygame.font.SysFont(
            "arial", 22, bold=True
        )

        self.small_font = pygame.font.SysFont(
            "arial", 17
        )

        self.cell_size = 36

        self.maze_x = 45
        self.maze_y = 165

        # Available algorithms
        self.algorithms = ["BFS", "DFS", "UCS", "A*"]

        self.selected_algorithm = "BFS"

        # Buttons
        self.run_button = pygame.Rect(
            730, 480, 280, 55
        )

        # Status message
        self.message = "Select an algorithm, then press Run Search"

        # Pac-Man start position
        self.start = (1, 1)

        # Goal position
        self.goal = (11, 13)

        # Ghosts: row, column, color
        self.ghosts = [
            (1, 13, (255, 70, 85)),     # Red ghost
            (5, 1, (255, 120, 190)),    # Pink ghost
            (9, 11, (70, 210, 255))     # Cyan ghost
        ]


    # ================= TEXT =================

    def draw_text(self, text, font, color, x, y):

        surface = font.render(
            text, True, color
        )

        self.screen.blit(surface, (x, y))


    # ================= MAZE =================

    def draw_maze(self):

        for row_index, row in enumerate(MAZE):

            for col_index, cell in enumerate(row):

                x = (
                    self.maze_x +
                    col_index * self.cell_size
                )

                y = (
                    self.maze_y +
                    row_index * self.cell_size
                )

                color = WALL if cell == 1 else PATH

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

        self.draw_start()
        self.draw_goal()
        self.draw_ghosts()


    # ================= PAC-MAN =================

    def draw_start(self):

        row, col = self.start

        center_x = (
            self.maze_x +
            col * self.cell_size +
            self.cell_size // 2
        )

        center_y = (
            self.maze_y +
            row * self.cell_size +
            self.cell_size // 2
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

        row, col = self.goal

        center_x = (
            self.maze_x +
            col * self.cell_size +
            self.cell_size // 2
        )

        center_y = (
            self.maze_y +
            row * self.cell_size +
            self.cell_size // 2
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

            center_x = (
                self.maze_x +
                col * self.cell_size +
                self.cell_size // 2
            )

            center_y = (
                self.maze_y +
                row * self.cell_size +
                self.cell_size // 2
            )

            radius = self.cell_size // 2 - 3

            # Ghost head

            pygame.draw.circle(
                self.screen,
                color,
                (center_x, center_y - 2),
                radius
            )

            # Ghost body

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

            # Ghost bottom waves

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
            label.get_rect(
                center=self.run_button.center
            )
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
            (690, 150, 350, 500),
            border_radius=15
        )

        self.draw_algorithm_buttons()

        self.draw_run_button()

        # Status

        self.draw_text(
            "STATUS",
            self.font,
            WHITE,
            730,
            565
        )

        self.draw_text(
            self.message,
            self.small_font,
            MUTED,
            730,
            605
        )

        pygame.display.flip()


    # ================= MOUSE EVENTS =================

    def handle_click(self, position):

        for index, algorithm in enumerate(self.algorithms):

            x = 730 + (index % 2) * 145

            y = 230 + (index // 2) * 65

            rect = pygame.Rect(
                x, y, 130, 48
            )

            if rect.collidepoint(position):

                self.selected_algorithm = algorithm

                self.message = f"{algorithm} selected"

                return

        if self.run_button.collidepoint(position):

            self.message = (
                f"{self.selected_algorithm} is ready to be connected!"
            )


    # ================= GAME LOOP =================

    def run(self):

        running = True

        while running:

            for event in pygame.event.get():

                if event.type == pygame.QUIT:

                    running = False

                elif event.type == pygame.MOUSEBUTTONDOWN:

                    if event.button == 1:

                        self.handle_click(event.pos)

            self.draw_interface()

            self.clock.tick(60)

        pygame.quit()
        sys.exit()
