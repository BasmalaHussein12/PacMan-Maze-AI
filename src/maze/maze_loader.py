
import json
from pathlib import Path

from .maze import Maze


def load_maze(file_path: str) -> Maze:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Maze file not found: {path}")

    if path.suffix.lower() != ".json":
        raise ValueError("Maze file must have a .json extension.")

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError("Invalid JSON maze file.") from error

    required_keys = {"grid", "start", "goal"}

    if not isinstance(data, dict) or not required_keys.issubset(data):
        raise ValueError(
            "Maze JSON must contain grid, start, and goal."
        )

    return Maze(
        grid=data["grid"],
        start=data["start"],
        goal=data["goal"]
    )


def save_maze(maze: Maze, file_path: str):
    path = Path(file_path)

    if path.suffix.lower() != ".json":
        raise ValueError("Maze file must have a .json extension.")

    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(maze.to_dict(), file, indent=4)
