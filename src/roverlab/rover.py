from dataclasses import dataclass, field
from enum import Enum

from roverlab.grid import Position


class Heading(str, Enum):
    NORTH = "north"
    EAST = "east"
    SOUTH = "south"
    WEST = "west"


def heading_from_step(start: Position, end: Position) -> Heading:
    sx, sy = start
    ex, ey = end
    dx = ex - sx
    dy = ey - sy

    if abs(dx) + abs(dy) != 1:
        raise ValueError(f"Move must be one orthogonal step: {start} -> {end}")

    if dx == 1:
        return Heading.EAST

    if dx == -1:
        return Heading.WEST

    if dy == 1:
        return Heading.SOUTH

    return Heading.NORTH


@dataclass
class Rover:
    position: Position
    heading: Heading = Heading.NORTH
    battery: int = 100
    speed: int = 1
    path: list[Position] = field(default_factory=list)
    history: list[Position] = field(default_factory=list)
    distance_traveled: int = 0

    def __post_init__(self) -> None:
        if self.battery < 0:
            raise ValueError("Battery cannot be negative")

        if self.speed < 1:
            raise ValueError("Speed must be at least 1")

        if not self.history:
            self.history.append(self.position)

    @property
    def is_depleted(self) -> bool:
        return self.battery <= 0

    @property
    def next_waypoint(self) -> Position | None:
        if len(self.path) < 2:
            return None

        return self.path[1]

    def assign_path(self, path: list[Position]) -> None:
        if not path:
            raise ValueError("Path cannot be empty")

        if path[0] != self.position:
            raise ValueError(
                f"Path must start at the rover position: {self.position}"
            )

        self.path = list(path)

    def clear_path(self) -> None:
        self.path = []

    def move_to(self, position: Position) -> None:
        if self.is_depleted:
            raise ValueError("Rover battery is depleted")

        self.heading = heading_from_step(self.position, position)
        self.position = position
        self.battery -= 1
        self.distance_traveled += 1
        self.history.append(position)

        if not self.path:
            return

        if len(self.path) > 1 and self.path[1] == position:
            self.path.pop(0)
        elif self.path[0] != position:
            self.path = [position]