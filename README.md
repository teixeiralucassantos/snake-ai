# snake-ai

A Snake AI - built entirely from scratch - picks the snake's next
move by finding the shortest path to the food with breadth-first
search, falling back to whichever safe move leaves the most open
space when no path to the food currently exists.

## Decisions worth knowing

- **The snake's own body blocks the path search, except its
  tail**: every body segment is impassable, except the last segment
  (the tail), which is about to move out of the way on the very
  next step, so blocking it would wrongly forbid a cell that will
  actually be free by the time the head gets there.
- **"No path to the food" doesn't mean "no safe move"**: the
  shortest route can be temporarily blocked (often by the snake's
  own coils) while a safe move still exists - the fallback counts
  how many cells are reachable from each candidate next move via
  flood fill and picks whichever maximizes that reachable area.
- **The fallback prioritizes open space, not "closer to the
  food"**: greedily moving toward the food in a straight line is
  exactly what traps a snake in its own coils; maximizing open space
  keeps it alive long enough for a path to the food to open back up.

## Usage

```python
from snake_ai import choose_direction

next_head = choose_direction(snake, food, grid_size=10)
```

## Tests

`pytest` (5 tests, including a tail-exclusion loop case and a full
simulated game) plus an end-to-end demo: a 300-step game with
randomly relocated food confirming sustained survival and growth,
and a coiled-snake scenario exercising the open-space fallback.

- `test_a_simulated_snake_survives_many_steps_without_self_collision`
  is the strongest available correctness check - it runs the AI's
  own decisions forward through many real game steps and asserts
  the snake never collides with itself, rather than just checking
  one isolated decision.

## Known limitations

- The flood-fill fallback measures raw reachable area, not whether
  that area can sustain the snake as it continues to grow - on a
  tightly coiled, nearly-full board it can still eventually trap
  itself.
- Assumes a static food position chosen by the caller each step; it
  has no say in where new food appears.
