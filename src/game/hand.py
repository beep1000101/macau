import numpy as np
from numpy.typing import NDArray

__all__ = ["Hand"]


class Hand:
    """Represent a player's cards as a 52-element presence vector."""

    def __init__(self) -> None:
        """Initialize an empty hand."""
        self.cards: NDArray[np.int_] = np.zeros(52, dtype=np.int8)

    def add_card(self, card_index: int) -> None:
        """Add a card to the hand.

        Parameters
        ----------
        card_index : int
            Index of the card to add.
        """
        self.cards[card_index] = 1

    def pop_card(self, card_index: int) -> int:
        """Remove and return a card from the hand.

        Parameters
        ----------
        card_index : int
            Index of the card to remove.

        Returns
        -------
        int
            Index of the removed card.

        Raises
        ------
        ValueError
            If the card is not in the hand.
        """
        if not self.cards[card_index]:
            raise ValueError(f"Card {card_index} is not in the hand.")

        self.cards[card_index] = 0
        return card_index

    def has_card(self, card_index: int) -> bool:
        """Return whether the hand contains a specified card.

        Parameters
        ----------
        card_index : int
            Index of the card to check.

        Returns
        -------
        bool
            Whether the card is in the hand.
        """
        return bool(self.cards[card_index])

    def card_indices(self) -> list[int]:
        """Return the card indices currently held.

        Returns
        -------
        list[int]
            Indices of cards present in the hand.
        """
        return np.flatnonzero(self.cards).tolist()

    @property
    def number_of_cards(self) -> int:
        """Return the number of cards in the hand."""
        return int(self.cards.sum())

    @property
    def show_hand(self) -> NDArray[np.int_]:
        """Return the hand's card-presence vector.

        Returns
        -------
        NDArray[np.int_]
            A 52-element vector with one for each held card.
        """
        return self.cards
