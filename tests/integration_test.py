
import pytest

pygame = pytest.importorskip("pygame")

from src.game.renderer import PacManInterface


@pytest.fixture
def interface():
    # Create the interface without opening a Pygame window
    ui = PacManInterface.__new__(PacManInterface)

    ui.algorithms = ["BFS", "DFS", "UCS", "A*"]
    ui.selected_algorithm = "BFS"
    ui.run_button = pygame.Rect(730, 480, 280, 55)
    ui.message = "Select an algorithm, then press Run Search"

    return ui


@pytest.mark.parametrize(
    "algorithm",
    ["BFS", "DFS", "UCS", "A*"]
)
def test_algorithm_selection(interface, algorithm):
    positions = {
        "BFS": (750, 250),
        "DFS": (900, 250),
        "UCS": (750, 315),
        "A*": (900, 315)
    }

    interface.handle_click(positions[algorithm])

    assert interface.selected_algorithm == algorithm
    assert interface.message == f"{algorithm} selected"


def test_run_button_is_detected(interface):
    interface.handle_click(interface.run_button.center)

    assert "ready to be connected" in interface.message


def test_ui_has_all_four_algorithms(interface):
    assert interface.algorithms == ["BFS", "DFS", "UCS", "A*"]
