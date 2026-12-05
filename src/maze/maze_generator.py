
import random

from .maze import Maze


class MazeGenerator:

    DIRECTIONS = [
        (-2, 0),
        (2, 0),
        (0, -2),
        (0, 2)
    ]

    def __init__(self, rows=15, cols=15, seed=None):
        if rows < 5 or cols < 5:
            raise ValueError("Maze dimensions must be at least 5.")

        if rows % 2 == 0 or cols % 2 == 0:
            raise ValueError("Maze dimensions must be odd numbers.")

        self.rows = rows
        self.cols = cols
        self.random = random.Random(seed)

    def generate(self) -> Maze:
        grid = [
            [1 for _ in range(self.cols)]
            for _ in range(self.rows)
        ]

        start = (1, 1)
        goal = (self.rows - 2, self.cols - 2)

        stack = [start]
        visited = {start}

        grid[start[0]][start[1]] = 0

        while stack:
            current_row, current_col = stack[-1]

            directions = self.DIRECTIONS[:]
            self.random.shuffle(directions)

            unvisited = []

            for row_change, col_change in directions:
                next_row = current_row + row_change
                next_col = current_col + col_change

                next_position = (next_row, next_col)

                if (
                    1 <= next_row < self.rows - 1
                    and 1 <= next_col < self.cols - 1
                    and next_position not in visited
                ):
                    unvisited.append(
                        (next_position, row_change, col_change)
                    )

            if not unvisited:
                stack.pop()
                continue

            next_position, row_change, col_change = (
                unvisited[0]
            )

            middle_row = current_row + row_change // 2
            middle_col = current_col + col_change // 2

            grid[middle_row][middle_col] = 0

            next_row, next_col = next_position
            grid[next_row][next_col] = 0

            visited.add(next_position)
            stack.append(next_position)

        return Maze(
            grid=grid,
            start=start,
            goal=goal
        )


def generate_maze(rows=15, cols=15, seed=None) -> Maze:
    generator = MazeGenerator(rows, cols, seed)
    return generator.generate()
