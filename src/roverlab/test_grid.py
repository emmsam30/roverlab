from roverlab.grid import GridMap


def test_position_inside_bounds_is_valid():
    grid = GridMap(width=5, height=5, obstacles=set())

    assert grid.is_valid((2, 2))


def test_position_outside_bounds_is_invalid():
    grid = GridMap(width=5, height=5, obstacles=set())

    assert not grid.is_valid((5, 5))


def test_obstacle_position_is_invalid():
    grid = GridMap(width=5, height=5, obstacles={(2, 2)})

    assert not grid.is_valid((2, 2))


def test_neighbors_excludes_obstacles():
    grid = GridMap(width=5, height=5, obstacles={(2, 2)})

    neighbors = grid.neighbors((2, 1))

    assert (2, 2) not in neighbors
    assert (3, 1) in neighbors
    assert (1, 1) in neighbors
    assert (2, 0) in neighbors