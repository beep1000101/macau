import random
from typing import Final


class DeckConfig:
    """Configuration values for a deck."""

    NUMBER_OF_CARDS: Final[int] = 52
    EMPTY_DECK: Final[list] = []


class Deck:
    """Represent a standard deck of 52 cards."""

    def __init__(self, cards: list):
        """Initialize the deck with cards numbered from 0 through 51."""
        self.cards = cards
        random.shuffle(self.cards)

    def shuffle(self):
        """Shuffle the cards in the deck."""
        random.shuffle(self.cards)

    def draw(self):
        """Remove and return the top card from the deck."""
        return self.cards.pop()

    def add(self, card: int):
        """Add a card to the deck."""
        self.cards.append(card)

    def reinitialize(self, cards: list[int]):
        """Replace the deck with the provided cards in shuffled order."""
        self.cards = cards
        random.shuffle(self.cards)

    @staticmethod
    def initialize_deck():
        """Create and return a shuffled standard deck."""
        return Deck(cards=list(range(DeckConfig.NUMBER_OF_CARDS)))

    @staticmethod
    def initialize_discard_deck() -> Deck:
        """Create and return an empty discard deck."""
        return Deck(cards=DeckConfig.EMPTY_DECK)

    @property
    def top_card(self):
        """Return top card."""
        return self.cards[-1]

    @property
    def number_of_cards(self):
        """Return number of cards in the deck."""
        return len(self.cards)
