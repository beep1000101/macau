from dataclasses import dataclass, field

from agents.base import DRAW_ACTION
from game.cards import Deck
from game.player import Player
from game.rules import legal_moves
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
        """Deal initial cards and move the first card to the discard deck."""
        self._deal_initial_cards()
        self.discard_deck.add(self.draw_deck.draw())

    def _deal_initial_cards(self) -> None:
        """Deal the configured number of cards to each player."""
        for _ in range(self.game_config.initial_cards):
            for player in self.players:
                player.hand.add_card(self.draw_deck.draw())

    def _reshuffle_discard_deck(self) -> None:
        """Move old discard cards into the draw deck and shuffle them."""
        if self.discard_deck.number_of_cards <= 1:
            raise RuntimeError("Cannot draw: no cards are available to recycle.")

        top_card = self.discard_deck.top_card
        recyclable_cards = self.discard_deck.cards[:-1]
        self.draw_deck.reinitialize(recyclable_cards)
        self.discard_deck.reinitialize([top_card])

    def _draw_card(self) -> int:
        """Draw a card, recycling the discard deck when necessary."""
        if self.draw_deck.number_of_cards == 0:
            self._reshuffle_discard_deck()
        return self.draw_deck.draw()

    def play(self) -> int:
        while True:
            player_index, has_won = self.play_turn()
            if has_won:
                break
        return player_index

    def play_turn(self) -> tuple[int, bool]:
        player = self.players[self.current_player]

        legal_moves_card_vector = legal_moves(
            current_hand=player.hand.show_hand,
            top_card=self.discard_deck.top_card,
        )
        action = player.brain.select_move(legal_moves_card_vector)

        if action == DRAW_ACTION:
            player.hand.add_card(self._draw_card())
        else:
            self.discard_deck.add(player.hand.pop_card(action))

        player_index = self.current_player
        self.current_player = (self.current_player + 1) % len(self.players)

        return player_index, player.hand.number_of_cards == 0
