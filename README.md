# RoverLab

RoverLab is a small autonomous rover simulation and path-planning package.
It models a rover moving across a grid map, uses A* path planning to reach a
goal, and advances missions one simulation tick at a time.

## What It Includes

- `GridMap`: a rectangular grid with obstacle-aware position validation.
- `AStarPlanner`: an A* planner that finds orthogonal paths through the grid.
- `Rover`: rover state, including position, heading, battery, speed, assigned
  path, movement history, and distance traveled.
- `Simulation`: a mission loop that sets goals, steps the rover forward,
  replans when the next waypoint becomes blocked, and reports mission status.

## Project Layout

```text
roverlab/
+-- pyproject.toml
+-- src/
|   +-- roverlab/
|       +-- __init__.py
|       +-- grid.py
|       +-- planner.py
|       +-- rover.py
|       +-- simulation.py
+-- tests/
    +-- test_grid.py
    +-- test_planner.py
    +-- test_rover.py
    +-- test_simulation.py
```

## Requirements

- Python 3.10 or newer
- `pytest` for running the test suite

The package itself currently has no runtime dependencies.

## Setup

From the project root:

```powershell
cd C:\Users\emman\projects\roverlab
python -m venv .venv
.\.venv\Scripts\python -m pip install -e .
.\.venv\Scripts\python -m pip install pytest
```

If you prefer activating the virtual environment first:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m pip install pytest
```

## Run the Tests

```powershell
python -m pytest
```

Or with the virtual environment Python directly:

```powershell
.\.venv\Scripts\python -m pytest
```

## Quick Example

```python
from roverlab import GridMap, MissionStatus, Rover, Simulation


grid = GridMap(
    width=5,
    height=5,
    obstacles={(2, 2)},
)

rover = Rover(
    position=(0, 0),
    speed=1,
    battery=20,
)

simulation = Simulation(grid=grid, rover=rover)
simulation.set_goal((4, 4))

while simulation.status == MissionStatus.RUNNING:
    simulation.step()
    print(
        f"tick={simulation.tick} "
        f"position={rover.position} "
        f"heading={rover.heading.value} "
        f"battery={rover.battery}"
    )

print("final status:", simulation.status.value)
print("history:", rover.history)
```

You can run the example from PowerShell without creating a separate file:

```powershell
@'
from roverlab import GridMap, MissionStatus, Rover, Simulation

grid = GridMap(width=5, height=5, obstacles={(2, 2)})
rover = Rover(position=(0, 0), speed=1, battery=20)
simulation = Simulation(grid=grid, rover=rover)

simulation.set_goal((4, 4))

while simulation.status == MissionStatus.RUNNING:
    simulation.step()
    print(f"tick={simulation.tick} position={rover.position} battery={rover.battery}")

print("final status:", simulation.status.value)
print("history:", rover.history)
'@ | python
```

## Core Concepts

### Grid Coordinates

Positions are represented as `(x, y)` tuples:

```python
Position = tuple[int, int]
```

The top-left position is `(0, 0)`. The grid accepts movement in four
orthogonal directions: east, west, south, and north.

### Obstacles

Obstacles are stored as a set of blocked positions:

```python
grid = GridMap(width=5, height=5, obstacles={(1, 2), (2, 2)})
```

`GridMap.is_valid()` returns `False` for positions outside the grid or inside
the obstacle set.

### Planning

`AStarPlanner.plan()` returns a full path from a start position to a goal:

```python
from roverlab import AStarPlanner, GridMap


grid = GridMap(width=5, height=5, obstacles=set())
planner = AStarPlanner()

path = planner.plan(grid, start=(0, 0), goal=(4, 4))
```

The path includes both the start and goal positions.

### Simulation

`Simulation.step()` advances the mission by one tick. On each tick, the rover
moves up to `rover.speed` positions, as long as it has battery and the mission
is still running.

Mission statuses:

- `IDLE`: no goal has been set.
- `RUNNING`: the rover is actively moving toward a goal.
- `COMPLETE`: the rover reached the goal.
- `BLOCKED`: no valid path to the goal exists.
- `OUT_OF_POWER`: the rover battery reached zero before the mission completed.

## Development Notes

The current project is intentionally compact. Good next improvements would be:

- Add a command-line interface, such as `roverlab simulate`.
- Add terrain costs for mud, rocks, hills, or charging zones.
- Add telemetry summaries for mission duration, replans, and battery usage.
- Add dynamic obstacle scenarios.
- Add alternative planners, such as breadth-first search or Dijkstra.
- Add a simple text or web visualization of the grid, rover, obstacles, and
  planned path.
