import heapq
from roverlab.grid import GridMap, Position


def manhattan_distance(a: Position, b: Position) -> int:
    ax, ay = a
    bx, by = b

    return abs(ax - bx) + abs(ay - by)

class AStarPlanner:
    def plan(self, grid: GridMap, start: Position, goal: Position) -> list[Position]:
        if not grid.is_valid(start):
            raise ValueError(f"Start position is invalid: {start}")
        
        if not grid.is_valid(goal):
            raise ValueError(f"Goal position is invalid: {goal}")

        if start == goal:
            return [start]
        
        frontier: list[tuple[int, Position]] = []
        heapq.heappush(frontier, (0, start))

        came_from: dict[Position, Position | None] = {
            start: None,
        }

        cost_so_far: dict[Position, int] = {
            start: 0,
        }

        while frontier:
            _, current = heapq.heappop(frontier)

            if current == goal:
                break

            for neighbor in grid.neighbors(current):
                new_cost = cost_so_far[current] + 1
            
                if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                    cost_so_far[neighbor] = new_cost

                    priority = new_cost + manhattan_distance(neighbor, goal)
                    heapq.heappush(frontier, (priority, neighbor))

                    came_from[neighbor] = current

        if goal not in came_from:
            raise ValueError(f"No path found from {start} to {goal}")

        return self._reconstruct_path(came_from, start, goal)
        
    def _reconstruct_path(
            self,
            came_from: dict[Position, Position | None],
            start: Position, 
            goal: Position,
    ) -> list[Position]:
        current = goal
        path = [current]

        while current != start:
            current = came_from[current]
            path.append(current)

        path.reverse()
        return path
