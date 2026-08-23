from dataclasses import dataclass

from agents.base import Brain
from game.hand import Hand


@dataclass
class Player:
    hand: Hand
    brain: Brain
