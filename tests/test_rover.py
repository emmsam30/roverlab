import pytest

from roverlab.rover import Heading, Rover


def test_rover_tracks_movement_state():
    rover = Rover(position=(0, 0), battery=3)
    rover.assign_path([(0, 0), (1, 0), (2, 0)])

    rover.move_to((1, 0))

    assert rover.position == (1, 0)
    assert rover.heading == Heading.EAST
    assert rover.battery == 2
    assert rover.distance_traveled == 1
    assert rover.history == [(0, 0), (1, 0)]
    assert rover.path == [(1, 0), (2, 0)]


def test_rover_rejects_diagonal_moves():
    rover = Rover(position=(0, 0))

    with pytest.raises(ValueError):
        rover.move_to((1, 1))


def test_rover_rejects_empty_path():
    rover = Rover(position=(0, 0))

    with pytest.raises(ValueError):
        rover.assign_path([])