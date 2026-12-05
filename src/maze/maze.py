
from typing import List, Tuple, Optional

Position = Tuple[int, int]


class Maze:
    WALL = 1
    PATH = 0

    DIRECTIONS = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    def __init__(
        self,
        grid: List[List[int]],
        start: Position,
        goal: Position
    ):
        self.grid = [row[:] for row in grid]
        self.start = tuple(start)
        self.goal = tuple(goal)

        self._validate()

        self.rows = len(self.grid)
        self.cols = len(self.grid[0])

    def _validate(self):
        if not self.grid or not self.grid[0]:
            raise ValueError("Maze grid cannot be empty.")

        row_length = len(self.grid[0])

        if any(len(row) != row_length for row in self.grid):
            raise ValueError("All maze rows must have the same length.")

        if any(cell not in (self.PATH, self.WALL)
               for row in self.grid for cell in row):
            raise ValueError("Maze cells must be 0 or 1.")

        if not self.is_valid_position(self.start):
            raise ValueError("Invalid start position.")

        if not self.is_valid_position(self.goal):
            raise ValueError("Invalid goal position.")

        if self.is_wall(self.start):
            raise ValueError("Start position cannot be a wall.")

        if self.is_wall(self.goal):
            raise ValueError("Goal position cannot be a wall.")

    def get_start(self) -> Position:
        return self.start

    def get_goal(self) -> Position:
        return self.goal

    def get_rows(self) -> int:
        return len(self.grid)

    def get_cols(self) -> int:
        return len(self.grid[0])

    def is_valid_position(self, position: Position) -> bool:
        if not isinstance(position, (tuple, list)) or len(position) != 2:
            return False

        row, col = position

        return (
            isinstance(row, int)
            and isinstance(col, int)
            and 0 <= row < len(self.grid)
            and 0 <= col < len(self.grid[0])
        )

    def is_wall(self, position: Position) -> bool:
        if not self.is_valid_position(position):
            return True

        row, col = position
        return self.grid[row][col] == self.WALL

    def is_walkable(self, position: Position) -> bool:
        return (
            self.is_valid_position(position)
            and not self.is_wall(position)
        )

    def get_neighbors(self, position: Position) -> List[Position]:
        if not self.is_walkable(position):
            return []

        row, col = position
        neighbors = []

        for row_change, col_change in self.DIRECTIONS:
            neighbor = (
                row + row_change,
                col + col_change
            )

            if self.is_walkable(neighbor):
                neighbors.append(neighbor)

        return neighbors

    def get_cell(self, position: Position) -> Optional[int]:
        if not self.is_valid_position(position):
            return None

        row, col = position
        return self.grid[row][col]

    def get_grid(self) -> List[List[int]]:
        return [row[:] for row in self.grid]

    def display(self):
        for row_index, row in enumerate(self.grid):
            cells = []

            for col_index, cell in enumerate(row):
                position = (row_index, col_index)

                if position == self.start:
                    cells.append("S")
                elif position == self.goal:
                    cells.append("G")
                elif cell == self.WALL:
                    cells.append("#")
                else:
                    cells.append(".")

            print(" ".join(cells))

    def to_dict(self) -> dict:
        return {
            "grid": self.get_grid(),
            "start": list(self.start),
            "goal": list(self.goal)
        }

    def __str__(self) -> str:
        return "\n".join(
            " ".join(
                "S" if (r, c) == self.start
                else "G" if (r, c) == self.goal
                else "#" if cell == self.WALL
                else "."
                for c, cell in enumerate(row)
            )
            for r, row in enumerate(self.grid)
        )
