import random
from typing import Final

__all__ = ["Deck"]


class _DeckConfig:
    """Configuration values for a deck."""

    NUMBER_OF_CARDS: Final[int] = 52


class Deck:
    """Represent a standard deck of 52 cards."""

    def __init__(self, cards: list) -> None:
        """Initialize the deck with and shuffle the provided cards.

        Parameters
        ----------
        cards : list[int]
            Card indices to place in the deck.
        """
        self.cards = cards
        random.shuffle(self.cards)

    def shuffle(self) -> None:
        """Shuffle the cards in place."""
        random.shuffle(self.cards)

    def draw(self) -> int:
        """Remove and return the top card from the deck.

        Returns
        -------
        int
            The card index removed from the deck.

        Raises
        ------
        IndexError
            If the deck is empty.
        """
        return self.cards.pop()

    def add(self, card: int) -> None:
        """Add a card to the top of the deck.

        Parameters
        ----------
        card : int
            Card index to add.
        """
        self.cards.append(card)

    def reinitialize(self, cards: list[int]) -> None:
        """Replace the deck with the provided cards and shuffle them.

        Parameters
        ----------
        cards : list[int]
            Card indices to place in the deck.
        """
        self.cards = cards
        random.shuffle(self.cards)

    @staticmethod
    def initialize_deck() -> Deck:
        """Create and return a shuffled standard deck."""
        return Deck(cards=list(range(_DeckConfig.NUMBER_OF_CARDS)))

    @staticmethod
    def initialize_discard_deck() -> Deck:
        """Create and return an empty discard deck."""
        return Deck(cards=[])

    @property
    def top_card(self) -> int:
        """Return the card currently on top of the deck.

        Returns
        -------
        int
            Top card index.

        Raises
        ------
        IndexError
            If the deck is empty.
        """
        return self.cards[-1]

    @property
    def number_of_cards(self) -> int:
        """Return the number of cards in the deck."""
        return len(self.cards)
