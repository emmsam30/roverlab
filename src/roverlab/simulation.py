from dataclasses import dataclass, field
from enum import Enum

from roverlab.grid import GridMap, Position
from roverlab.planner import AStarPlanner
from roverlab.rover import Rover


class MissionStatus(str, Enum):
    IDLE = "idle"
    RUNNING = "running"
    COMPLETE = "complete"
    BLOCKED = "blocked"
    OUT_OF_POWER = "out_of_power"


@dataclass
class Simulation:
    grid: GridMap
    rover: Rover
    planner: AStarPlanner = field(default_factory=AStarPlanner)
    goal: Position | None = None
    tick: int = 0
    status: MissionStatus = MissionStatus.IDLE
    replans: int = 0

    def set_goal(self, goal: Position) -> MissionStatus:
        if not self.grid.is_valid(goal):
            raise ValueError(f"Goal position is invalid: {goal}")

        self.goal = goal
        self.rover.clear_path()

        if self.rover.position == goal:
            self.rover.assign_path([self.rover.position])
            self.status = MissionStatus.COMPLETE
            return self.status

        if self.rover.is_depleted:
            self.status = MissionStatus.OUT_OF_POWER
            return self.status

        self.status = MissionStatus.RUNNING
        self._ensure_path()
        return self.status

    def step(self) -> MissionStatus:
        if self.goal is None:
            self.status = MissionStatus.IDLE
            return self.status

        if self.status in {
            MissionStatus.COMPLETE,
            MissionStatus.BLOCKED,
            MissionStatus.OUT_OF_POWER,
        }:
            return self.status

        if self.rover.position == self.goal:
            self.status = MissionStatus.COMPLETE
            return self.status

        if self.rover.is_depleted:
            self.status = MissionStatus.OUT_OF_POWER
            return self.status

        self.tick += 1

        for _ in range(self.rover.speed):
            if self.rover.position == self.goal:
                self.status = MissionStatus.COMPLETE
                break

            if self.rover.is_depleted:
                self.status = MissionStatus.OUT_OF_POWER
                break

            if not self._ensure_path():
                break

            next_position = self.rover.next_waypoint
            if next_position is None:
                self.status = MissionStatus.COMPLETE
                break

            self.rover.move_to(next_position)

        if self.rover.position == self.goal:
            self.status = MissionStatus.COMPLETE
        elif self.rover.is_depleted:
            self.status = MissionStatus.OUT_OF_POWER
        elif self.status != MissionStatus.BLOCKED:
            self.status = MissionStatus.RUNNING

        return self.status

    def _ensure_path(self) -> bool:
        if self.goal is None:
            return False

        next_position = self.rover.next_waypoint

        if (
            self.rover.path
            and self.rover.path[0] == self.rover.position
            and next_position is not None
            and self.grid.is_valid(next_position)
        ):
            return True

        try:
            path = self.planner.plan(self.grid, self.rover.position, self.goal)
        except ValueError:
            self.rover.clear_path()
            self.status = MissionStatus.BLOCKED
            return False

        self.rover.assign_path(path)
        self.replans += 1

        return True
