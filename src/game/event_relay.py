import logging

import numpy as np
from numpy.typing import NDArray

from agents.base import DRAW_ACTION
from game.card_mapper import CardMapper
from game.cards import Deck
from game.player import Player
from game.settings import GameConfig

__all__ = ["EventRelay"]


class EventRelay:
    """Relay game events to a logger using readable card names."""

    def __init__(self, logger: logging.Logger | None = None) -> None:
        """Create an event relay.

        Parameters
        ----------
        logger : logging.Logger, optional
            Logger that receives relayed events. The module logger is used by
            default.
        """
        self.logger = logger or logging.getLogger(__name__)

    def round_initialized(
        self,
        game_config: GameConfig,
        players: list[Player],
        draw_deck: Deck,
        discard_deck: Deck,
    ) -> None:
        """Log the initial state of a round.

        Parameters
        ----------
        game_config : GameConfig
            Configuration used to initialize the round.
        players : list[Player]
            Players participating in the round.
        draw_deck : Deck
            Draw deck after initial setup.
        discard_deck : Deck
            Discard deck containing the opening card.
        """
        self.logger.info(
            "Round initialized: players=%d, cards_each=%d, draw_cards=%d, "
            "top_discard=%s",
            len(players),
            game_config.initial_cards,
            draw_deck.number_of_cards,
            CardMapper.map_card(discard_deck.top_card),
        )

    def turn_started(
        self,
        player: Player,
        legal_moves: NDArray[np.int8],
        top_card: int,
    ) -> None:
        """Log a player's hand, top discard, and legal cards.

        Parameters
        ----------
        player : Player
            Player whose turn is starting.
        legal_moves : NDArray[np.int8]
            Legal-card mask for the player.
        top_card : int
            Index of the top discard card.
        """
        hand_cards = [
            CardMapper.map_card(card_index) for card_index in player.hand.card_indices()
        ]
        legal_cards = [
            CardMapper.map_card(card_index)
            for card_index in np.flatnonzero(legal_moves)
        ]
        self.logger.debug(
            "Turn: player=%d, hand=%s, top_discard=%s, legal_cards=%s",
            player.player_number,
            hand_cards,
            CardMapper.map_card(top_card),
            legal_cards,
        )

    def action_taken(
        self,
        player: Player,
        action: int,
        draw_cards: int,
        discard_cards: int,
    ) -> None:
        """Log a player's action and resulting round counts.

        Parameters
        ----------
        player : Player
            Player who took the action.
        action : int
            Card index played or ``DRAW_ACTION``.
        draw_cards : int
            Number of cards remaining in the draw deck.
        discard_cards : int
            Number of cards in the discard deck.
        """
        action_description = (
            "draw" if action == DRAW_ACTION else CardMapper.map_card(action)
        )
        self.logger.info(
            "Player %d: action=%s, hand_cards=%d, draw_cards=%d, discard_cards=%d",
            player.player_number,
            action_description,
            player.hand.number_of_cards,
            draw_cards,
            discard_cards,
        )

    def discard_recycled(self, recycled_cards: list[int], top_card: int) -> None:
        """Log discard cards recycled into the draw deck.

        Parameters
        ----------
        recycled_cards : list[int]
            Card indices moved into the draw deck.
        top_card : int
            Card index preserved on top of the discard deck.
        """
        self.logger.info(
            "Recycled discard pile: cards=%d, top_discard=%s",
            len(recycled_cards),
            CardMapper.map_card(top_card),
        )

    def player_won(self, player: Player) -> None:
        """Log that a player won the round.

        Parameters
        ----------
        player : Player
            Player who has no cards remaining.
        """
        self.logger.info("Player %d won the round", player.player_number)
