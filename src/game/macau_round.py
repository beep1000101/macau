from dataclasses import dataclass, field

from game.cards import Deck
from game.player import Player
from game.settings import GameConfig


@dataclass
class MacauRound:
    """Represent the state of one game round.

    Parameters
    ----------
    game_config : GameConfig
        Configuration values for the round.
    players : list[Player]
        Players participating in the round.
    draw_deck : Deck, optional
        Deck from which cards are drawn.
    discard_deck : Deck, optional
        Deck containing played cards.
    current_player : int, optional
        Index of the player whose turn is active.

    Attributes
    ----------
    game_config : GameConfig
        Configuration values for the round.
    players : list[Player]
        Players participating in the round.
    draw_deck : Deck
        Deck from which cards are drawn.
    discard_deck : Deck
        Deck containing played cards.
    current_player : int
        Index of the player whose turn is active.
    """

    game_config: GameConfig
    players: list[Player]
    draw_deck: Deck = field(default_factory=Deck.initialize_deck)
    discard_deck: Deck = field(default_factory=Deck.initialize_discard_deck)
    current_player: int = 0

    def __post_init__(self) -> None:
        """Move the first card from the draw deck to the discard deck."""
        self.discard_deck.add(self.draw_deck.draw())
