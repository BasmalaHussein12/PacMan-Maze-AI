import os

# Must be set BEFORE pygame is imported so no real window / audio device is needed
# (works on CI machines and headless servers).
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pytest

pygame = pytest.importorskip("pygame")

from src.game.renderer import PacManInterface

ALGORITHMS = ["BFS", "DFS", "UCS", "A*"]


@pytest.fixture
def interface():
    # Build the REAL interface (runs __init__), using SDL's dummy video driver.
    ui = PacManInterface()
    yield ui
    pygame.quit()


def algorithm_button_center(ui, algorithm):
    """Compute the on-screen center of an algorithm button, the same way the UI lays them out."""
    index = ui.algorithms.index(algorithm)
    x = 730 + (index % 2) * 145
    y = 230 + (index // 2) * 65
    return pygame.Rect(x, y, 130, 48).center


def finish_animation(ui):
    """Advance the animation until Pac-Man reaches the end of the path."""
    for _ in range(len(ui.path) + 1):
        ui.update_animation(ui.animation_delay)


# ---------------- UI setup ----------------

def test_ui_has_all_four_algorithms(interface):
    assert interface.algorithms == ALGORITHMS
    assert set(interface.algorithm_functions) == set(ALGORITHMS)


def test_initial_state(interface):
    assert interface.selected_algorithm == "BFS"
    assert interface.path == []
    assert interface.metrics is None
    assert interface.pacman_position == interface.start


# ---------------- UI -> algorithm selection ----------------

@pytest.mark.parametrize("algorithm", ALGORITHMS)
def test_algorithm_selection(interface, algorithm):
    interface.handle_click(algorithm_button_center(interface, algorithm))

    assert interface.selected_algorithm == algorithm
    assert interface.message == f"{algorithm} selected"


def test_changing_algorithm_clears_previous_results(interface):
    interface.handle_click(interface.run_button.center)
    assert interface.path

    interface.handle_click(algorithm_button_center(interface, "DFS"))

    assert interface.path == []
    assert interface.explored == []
    assert interface.metrics is None
    assert interface.pacman_position == interface.start


# ---------------- UI -> maze -> algorithm -> metrics ----------------

@pytest.mark.parametrize("algorithm", ALGORITHMS)
def test_run_search_end_to_end(interface, algorithm):
    interface.handle_click(algorithm_button_center(interface, algorithm))
    interface.handle_click(interface.run_button.center)

    assert interface.path, f"{algorithm} found no path"
    assert interface.path[0] == interface.start
    assert interface.path[-1] == interface.goal
    assert interface.explored
    assert "Path found" in interface.message

    # every step must be a legal move between adjacent walkable cells
    for a, b in zip(interface.path, interface.path[1:]):
        assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1
        assert interface.maze.is_walkable(b)

    # metrics are calculated and consistent with the path
    assert interface.metrics is not None
    assert interface.metrics["path_found"] is True
    assert interface.metrics["path_length"] == len(interface.path) - 1
    assert interface.metrics["nodes_explored"] == len(interface.explored)


def test_optimal_algorithms_agree_on_path_length(interface):
    lengths = {}
    for algorithm in ["BFS", "UCS", "A*"]:
        interface.handle_click(algorithm_button_center(interface, algorithm))
        interface.handle_click(interface.run_button.center)
        lengths[algorithm] = len(interface.path)

    assert len(set(lengths.values())) == 1, lengths


def test_no_path_is_reported(interface):
    # Wall off the goal's neighbours so it is unreachable.
    goal_row, goal_col = interface.goal
    for neighbor in interface.maze.get_neighbors(interface.goal):
        interface.maze.grid[neighbor[0]][neighbor[1]] = interface.maze.WALL

    interface.handle_click(interface.run_button.center)

    assert interface.path == []
    assert "No path found" in interface.message
    assert interface.pacman_position == interface.start


# ---------------- Animation, pause, restart ----------------

def test_animation_moves_pacman_to_goal(interface):
    interface.handle_click(interface.run_button.center)
    finish_animation(interface)

    assert interface.pacman_position == interface.goal
    assert "Goal reached" in interface.message


def test_pause_stops_animation_and_resume_continues(interface):
    interface.handle_click(interface.run_button.center)

    interface.handle_click(interface.pause_button.center)
    assert interface.paused is True

    frozen_index = interface.animation_index
    interface.update_animation(interface.animation_delay)
    assert interface.animation_index == frozen_index

    interface.handle_click(interface.pause_button.center)
    assert interface.paused is False
    interface.update_animation(interface.animation_delay)
    assert interface.animation_index == frozen_index + 1


def test_pause_before_search_shows_hint(interface):
    interface.handle_click(interface.pause_button.center)

    assert interface.paused is False
    assert "Run a search first" in interface.message


def test_restart_resets_animation(interface):
    interface.handle_click(interface.run_button.center)
    finish_animation(interface)

    interface.handle_click(interface.restart_button.center)

    assert interface.pacman_position == interface.start
    assert interface.animation_index == 0
    assert interface.paused is False


def test_restart_before_search_shows_hint(interface):
    interface.handle_click(interface.restart_button.center)

    assert "Run a search before restarting" in interface.message


# ---------------- Rendering smoke test ----------------

def test_draw_interface_after_search_does_not_crash(interface):
    interface.handle_click(interface.run_button.center)
    interface.draw_interface()
