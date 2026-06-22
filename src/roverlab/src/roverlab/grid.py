from dataclasses import dataclass

Position = tuple[int, int]


@dataclass
class GridMap:
    width: int
    height: int
    obstacles: set[Position]

    def in_bounds(self, position: Position) -> bool:
        x, y = position
        return 0 <= x < self.width and 0 <= y < self.height
    
    def is_blocked(self, position: Position) -> bool:
        return position in self.obstacles
    
    def is_valid(self, position: Position) -> bool:
        return self.in_bounds(position) and not self.is_blocked(position)
    
    def neighbors(self, position: Position) -> list[Position]:
        x, y = position

        candidates = [
            (x + 1, y), 
            (x - 1, y),
            (x, y + 1),
            (x, y - 1),
        ]

        return [p for p in candidates if self.isvalid(p)]