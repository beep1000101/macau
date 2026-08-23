from dataclasses import dataclass, field

from game.cards import Deck
from game.player import Player
from game.settings import GameConfig


@dataclass
class Round:
    game_config: GameConfig
    players: list[Player]
    draw_deck: Deck = field(default_factory=Deck.initialize_deck)
    discard_deck: Deck = field(default_factory=Deck.initialize_discard_deck)
    current_player: int = 0

    def __post_init__(self) -> None:
        self.discard_deck.add(self.draw_deck.draw())
