"""A Snake AI - built from scratch - picks the snake's next move
by finding the shortest path to the food with breadth-first search,
falling back to whichever safe move leaves the most open space
when no path to the food currently exists.

## Why the snake's own body (minus its tail) blocks the path search

A snake dies by running into its own body or the walls, so the
pathfinding treats every current body segment as impassable -
except the very last segment (the tail), which is about to move out
of the way on the very next step as the snake advances, so blocking
it would wrongly forbid moving into a cell that will actually be
free by the time the snake's head gets there.

## Why "no path exists" doesn't mean "no safe move exists"

A snake can be in a position where the shortest route to the food is
currently blocked (often by its own body curling around) while
still having perfectly safe moves available - the AI doesn't give
up and crash in that case. `_flood_fill_size` counts how many cells
are reachable from a candidate next position, and the fallback picks
whichever immediately-safe move maximizes that reachable area -
heading toward open space rather than into a dead end, even without
a known route to the food.

## Why reachable-area size, not "closer to the food", is the
fallback's priority

Once no path to the food is known, greedily moving toward the food
in a straight line is exactly the behavior that traps a snake in its
own coils - maximizing open space is what keeps the snake alive long
enough for a path to the food to open up again as it continues to
move.
"""

from __future__ import annotations

from collections import deque

__all__ = ["choose_direction"]

_DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def _neighbors(position, grid_size):
    row, col = position
    for dr, dc in _DIRECTIONS:
        nr, nc = row + dr, col + dc
        if 0 <= nr < grid_size and 0 <= nc < grid_size:
            yield (nr, nc)


def _find_path(start, goal, blocked, grid_size):
    if start == goal:
        return [start]
    visited = {start}
    queue = deque([(start, [start])])
    while queue:
        current, path = queue.popleft()
        for neighbor in _neighbors(current, grid_size):
            if neighbor in visited or neighbor in blocked:
                continue
            new_path = path + [neighbor]
            if neighbor == goal:
                return new_path
            visited.add(neighbor)
            queue.append((neighbor, new_path))
    return None


def _flood_fill_size(start, blocked, grid_size):
    if start in blocked:
        return 0
    visited = {start}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for neighbor in _neighbors(current, grid_size):
            if neighbor not in visited and neighbor not in blocked:
                visited.add(neighbor)
                queue.append(neighbor)
    return len(visited)


def choose_direction(snake, food, grid_size):
    """`snake` is a list of `(row, col)` cells, head first. Returns
    the next head position to move to, or `None` if every move is
    immediately fatal."""
    head = snake[0]
    body_blocking = set(snake[:-1])

    path = _find_path(head, food, body_blocking, grid_size)
    if path and len(path) > 1:
        return path[1]

    candidates = [n for n in _neighbors(head, grid_size) if n not in body_blocking]
    if not candidates:
        return None

    def area_after_move(next_head):
        return _flood_fill_size(next_head, body_blocking - {next_head}, grid_size)

    return max(candidates, key=area_after_move)
