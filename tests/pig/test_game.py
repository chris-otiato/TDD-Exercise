"""Tests for pig.game."""

import pytest

from pig.game import PigGame

# Test list
# New game:
#   [x] First player starts
#   [x] Scores start at zero
#   [x] Turn total starts at zero
#   [x] New game is not over
#   [x] New game has no winner
#   [x] Default goal is 100 when none is given
#   [x] Goal of 1 is allowed
# Rolling:
#   [x] Roll returns the die value
#   [x] Roll from 2 to 6 adds to the turn total
#   [x] Roll from 2 to 6 keeps the current player
#   [x] Multiple rolls in a turn add up in turn total
#   [x] Rolling does not change the score
#   [x] Rolling a 1 resets the turn total and passes the turn
#   [x] Rolling a 1 keeps the score unchanged
# Holding:
#   [x] Hold adds the turn total to the score
#   [x] Hold resets the turn total to zero
#   [x] Hold without any roll passes the turn
#   [x] Hold without any roll keeps the score at zero
#   [x] Hold passes turn to next player when game is not won
# Taking turns:
#   [x] Turn goes round to the first player again (2, 3, and 4 players)
# Winning / game over:
#   [x] Score above goal on hold wins game and sets winner
#   [ ] Score exactly at goal on hold wins game and sets winner (bug edge case)
#   [x] Rolling after game is over raises RuntimeError
#   [x] Holding after game is over raises RuntimeError
# Games that cannot be created:
#   [x] One player raises ValueError
#   [x] Zero players raises ValueError
#   [x] Duplicate player names raise ValueError
#   [x] Goal less than 1 raises ValueError


class FakeDie:
    """A stand-in for dice.Die whose rolls are given in advance."""

    def __init__(self, *values: int) -> None:
        self.values = list(values)

    def roll(self) -> int:
        return self.values.pop(0)


@pytest.fixture
def game():
    """A two-player game with a low goal, so that a few rolls can win it."""
    return PigGame(["Ada", "Bo"], goal=20)


def test_the_first_player_starts(game):
    assert game.player == "Ada"


def test_the_scores_start_at_zero(game):
    assert game.scores == {"Ada": 0, "Bo": 0}


def test_the_turn_total_starts_at_zero(game):
    assert game.turn_total == 0


def test_a_new_game_is_not_over(game):
    assert not game.is_over()


def test_a_new_game_has_no_winner(game):
    assert game.winner is None


def test_the_goal_is_100_when_none_is_given():
    game = PigGame(["Ada", "Bo"])

    assert game.goal == 100


def test_a_goal_of_one_is_allowed():
    game = PigGame(["Ada", "Bo"], goal=1)

    assert game.goal == 1


def test_a_roll_returns_the_value_of_the_die(game):
    game.die = FakeDie(5)

    rolled_value = game.roll()

    assert rolled_value == 5


@pytest.mark.parametrize("roll_value", [2, 3, 4, 5, 6])
def test_a_roll_from_2_to_6_adds_to_the_turn_total(game, roll_value):
    game.die = FakeDie(roll_value)

    game.roll()

    assert game.turn_total == roll_value


@pytest.mark.parametrize("roll_value", [2, 3, 4, 5, 6])
def test_a_roll_from_2_to_6_keeps_the_current_player(game, roll_value):
    game.die = FakeDie(roll_value)
    current_player = game.player

    game.roll()

    assert game.player == current_player


def test_rolls_add_up_during_a_turn(game):
    game.die = FakeDie(4, 6)

    game.roll()
    game.roll()

    assert game.turn_total == 10


def test_rolls_do_not_change_the_score(game):
    game.die = FakeDie(3, 6)

    game.roll()
    game.roll()

    assert game.scores["Ada"] == 0


def test_a_1_loses_the_turn_total_and_passes_the_turn(game):
    game.die = FakeDie(6, 1)
    game.roll()

    game.roll()

    assert game.turn_total == 0
    assert game.player == "Bo"


def test_a_1_keeps_the_score(game):
    game.die = FakeDie(4, 1)
    game.roll()
    game.hold()
    game.hold()

    game.roll()

    assert game.scores["Ada"] == 4


def test_a_hold_adds_the_turn_total_to_the_score(game):
    game.die = FakeDie(6)
    game.roll()

    game.hold()

    assert game.scores["Ada"] == 6


def test_a_hold_resets_the_turn_total(game):
    game.die = FakeDie(3, 5)
    game.roll()
    game.roll()

    game.hold()

    assert game.turn_total == 0


def test_a_hold_without_any_roll_passes_the_turn(game):
    game.hold()

    assert game.player == "Bo"


def test_a_hold_without_any_roll_keeps_the_score_at_zero(game):
    game.hold()

    assert game.scores["Ada"] == 0


def test_a_hold_passes_the_turn_when_the_game_is_not_won(game):
    game.die = FakeDie(5)
    game.roll()

    game.hold()

    assert game.player == "Bo"


@pytest.mark.parametrize("count", [2, 3, 4])
def test_the_turn_goes_round_to_the_first_player_again(count):
    players = [f"Player {n}" for n in range(1, count + 1)]
    game = PigGame(players)

    for _ in range(count):
        game.hold()

    assert game.player == players[0]


def test_a_score_above_the_goal_wins(game):
    game.die = FakeDie(6, 5, 6, 5)
    for _ in range(4):
        game.roll()

    game.hold()

    assert game.winner == "Ada"


def test_pig_needs_at_least_two_players():
    with pytest.raises(ValueError, match="at least 2 players"):
        PigGame(["Ada"])


def test_pig_needs_at_least_two_players_also_with_none():
    with pytest.raises(ValueError, match="at least 2 players"):
        PigGame([])


def test_the_players_need_different_names():
    with pytest.raises(ValueError, match="the players need different names"):
        PigGame(["Ada", "Ada"])


def test_the_goal_must_be_at_least_1():
    with pytest.raises(ValueError, match="the goal must be at least 1"):
        PigGame(["Ada", "Bo"], goal=0)


def test_no_roll_after_the_game_is_over(game):
    game.die = FakeDie(6, 6, 6, 6, 4)
    for _ in range(4):
        game.roll()
    game.hold()

    with pytest.raises(RuntimeError, match="the game is over"):
        game.roll()


def test_no_hold_after_the_game_is_over(game):
    game.die = FakeDie(6, 6, 6, 6)
    for _ in range(4):
        game.roll()
    game.hold()

    with pytest.raises(RuntimeError, match="the game is over"):
        game.hold()


@pytest.mark.xfail(strict=True, reason="bug: a score exactly at the goal does not win")
def test_a_score_exactly_at_the_goal_wins(game):
    game.die = FakeDie(6, 6, 4, 4)
    for _ in range(4):
        game.roll()

    game.hold()

    assert game.winner == "Ada"
