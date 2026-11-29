# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from heapq import heappop, heappush

Coordinate = tuple[int, int]

NEIGHBORS = [
            (0, -1), # north
    (-1, 0),          (1,  0), # west, east
            (0,  1), # south
]

# manhatten 4 directional movement

def heuristic(a: Coordinate, b: Coordinate) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def find_path(
        start: Coordinate,
        goal: Coordinate, 
        walkable: set[Coordinate],

) -> list[Coordinate] | None:
    frontier = []
    heappush(frontier, (heuristic(start, goal), start))

    came_from : dict[Coordinate, Coordinate | None] = {start: None}
    cost_so_far = {start: 0}

    while frontier:
        _, current = heappop(frontier)

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = came_from[current]
            return list(reversed(path))

        for dx, dy in NEIGHBORS:
            neighbor = (current[0] + dx, current[1] + dy)

            if neighbor not in walkable:
                continue

            new_cost = cost_so_far[current] + 1

            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = current
                priority = new_cost + heuristic(neighbor, goal)
                heappush(frontier, (priority, neighbor))

    return None


