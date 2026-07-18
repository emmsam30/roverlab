from roverlab.grid import GridMap
from roverlab.rover import Rover
from roverlab.simulation import MissionStatus, Simulation


def test_simulation_moves_rover_by_speed_each_tick():
    grid = GridMap(width=5, height=5, obstacles=set())
    rover = Rover(position=(0, 0), speed=2)
    simulation = Simulation(grid=grid, rover=rover)

    status = simulation.set_goal((2, 0))
    assert status == MissionStatus.RUNNING

    status = simulation.step()

    assert status == MissionStatus.COMPLETE
    assert simulation.tick == 1
    assert rover.position == (2, 0)
    assert rover.distance_traveled == 2
    assert rover.history == [(0, 0), (1, 0), (2, 0)]


def test_simulation_reports_out_of_power():
    grid = GridMap(width=5, height=5, obstacles=set())
    rover = Rover(position=(0, 0), battery=1, speed=2)
    simulation = Simulation(grid=grid, rover=rover)

    simulation.set_goal((2, 0))
    status = simulation.step()

    assert status == MissionStatus.OUT_OF_POWER
    assert rover.position == (1, 0)
    assert rover.battery == 0


def test_simulation_replans_when_next_waypoint_is_blocked():
    grid = GridMap(width=5, height=5, obstacles=set())
    rover = Rover(position=(0, 0))
    simulation = Simulation(grid=grid, rover=rover)

    simulation.set_goal((2, 0))
    assert rover.next_waypoint == (1, 0)

    grid.obstacles.add((1, 0))
    status = simulation.step()

    assert status == MissionStatus.RUNNING
    assert simulation.replans == 2
    assert rover.position != (1, 0)
    assert rover.position in grid.neighbors((0, 0))


def test_simulation_reports_blocked_when_no_path_exists():
    grid = GridMap(width=3, height=1, obstacles={(1, 0)})
    rover = Rover(position=(0, 0))
    simulation = Simulation(grid=grid, rover=rover)

    status = simulation.set_goal((2, 0))

    assert status == MissionStatus.BLOCKED
    assert rover.path == []