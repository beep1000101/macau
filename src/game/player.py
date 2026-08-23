from dataclasses import dataclass

from agents.base import Brain
from game.hand import Hand


@dataclass
class Player:
    """Compose a player's hand with its decision-making brain.

    Parameters
    ----------
    hand : Hand
        Card state owned by the player.
    brain : Brain
        Decision-making implementation used by the player.
    """

    player_number: int
    hand: Hand
    brain: Brain
