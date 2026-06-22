import pytest

from roverlab.grid import GridMap
from roverlab.planner import AStarPlanner, manhattan_distance


def test_manhattan_distance():
    assert manhattan_distance((0, 0), (3, 4)) == 7
    assert manhattan_distance((2, 2), (2, 2)) == 0


def test_planner_returns_start_when_start_equals_goal():
    grid = GridMap(width=5, height=5, obstacles=set())

    planner = AStarPlanner()
    path = planner.plan(grid, start=(2, 2), goal=(2, 2))

    assert path == [(2, 2)]


def test_planner_rejects_invalid_start():
    grid = GridMap(width=5, height=5, obstacles={(0, 0)})

    planner = AStarPlanner()

    with pytest.raises(ValueError):
        planner.plan(grid, start=(0, 0), goal=(4, 4))


def test_planner_rejects_invalid_goal():
    grid = GridMap(width=5, height=5, obstacles={(4, 4)})

    planner = AStarPlanner()

    with pytest.raises(ValueError):
        planner.plan(grid, start=(0, 0), goal=(4, 4))


def test_reconstruct_path():
    planner = AStarPlanner()

    came_from = {
        (0, 0): None,
        (1, 0): (0, 0),
        (2, 0): (1, 0),
    }

    path = planner._reconstruct_path(
        came_from=came_from,
        start=(0, 0),
        goal=(2, 0),
    )

    assert path == [(0, 0), (1, 0), (2, 0)]


def test_astar_finds_path_without_obstacles():
    grid = GridMap(width=5, height=5, obstacles=set())

    planner = AStarPlanner()
    path = planner.plan(grid, start=(0, 0), goal=(4, 4))

    assert path[0] == (0, 0)
    assert path[-1] == (4, 4)
    assert len(path) == 9