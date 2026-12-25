from snake_ai import choose_direction


class TestPathfindingToFood:
    def test_moves_directly_toward_food_on_a_clear_grid(self):
        move = choose_direction([(5, 5)], food=(2, 5), grid_size=10)
        assert move == (4, 5)

    def test_never_moves_directly_into_its_own_body(self):
        snake = [(5, 5), (5, 4), (5, 3), (5, 2), (4, 2), (3, 2)]
        move = choose_direction(snake, food=(0, 0), grid_size=10)
        assert move != (5, 4)


class TestTailExclusion:
    def test_can_move_into_the_cell_its_tail_currently_occupies(self):
        """A snake chasing its own tail in a tight loop must be
        allowed to move into the tail's current cell, since the
        tail will have vacated it by the time the head arrives."""
        loop_snake = [(0, 1), (0, 0), (1, 0), (1, 1)]
        move = choose_direction(loop_snake, food=(5, 5), grid_size=2)
        assert move == (1, 1)


class TestFallbackWhenNoPathExists:
    def test_still_returns_a_safe_move_when_one_exists(self):
        snake = [(1, 1), (1, 2), (1, 3)]
        move = choose_direction(snake, food=(5, 5), grid_size=10)
        assert move is not None
        assert move not in snake[:-1]


class TestFullSimulatedGame:
    def test_a_simulated_snake_survives_many_steps_without_self_collision(self):
        """Plays out many steps of the snake eating and growing,
        using choose_direction for every move, confirming it never
        collides with its own body."""
        grid_size = 8
        snake = [(grid_size // 2, grid_size // 2)]
        food = (0, 0)
        survived = 0

        for _ in range(100):
            move = choose_direction(snake, food, grid_size)
            if move is None:
                break
            assert move not in snake[:-1]

            ate = move == food
            new_snake = [move] + snake
            if not ate:
                new_snake = new_snake[:-1]
            else:
                free_cells = [
                    (r, c)
                    for r in range(grid_size)
                    for c in range(grid_size)
                    if (r, c) not in new_snake
                ]
                if not free_cells:
                    break
                food = free_cells[0]
            snake = new_snake
            survived += 1

        assert survived >= 20
