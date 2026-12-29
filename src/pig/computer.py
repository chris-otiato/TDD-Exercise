"""Computer players for Pig."""

from pig.game import PigGame


class HoldAt:
    """A strategy for Pig: roll until the turn total reaches a limit, then hold.

    The player also holds below the limit when holding wins the game.
    """

    def __init__(self, limit: int = 20) -> None:
        self.limit = limit

    def wants_to_roll(self, game: PigGame) -> bool:
        """True when the current player should roll again, False when they should hold."""
        reached_the_limit = game.turn_total >= self.limit
        holding_wins = game.scores[game.player] + game.turn_total >= game.goal
        return not (reached_the_limit or holding_wins)


def play_turn(game, strategy):
    rolls = []
    while strategy.wants_to_roll(game):
        value = game.roll()
        rolls.append(value)
        if value == 1:
            return rolls
    game.hold()
    return rolls
