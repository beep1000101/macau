import random


class Deck:
    """Represent a standard deck of 52 cards."""

    def __init__(self):
        """Initialize the deck with cards numbered from 0 through 51."""
        self.cards = list(range(52))

    def shuffle(self):
        """Shuffle the cards in the deck."""
        self.cards = random.shuffle(self.cards)

    def draw(self):
        """Remove and return the top card from the deck."""
        return self.cards.pop()

    def reinitialize(self, cards: list[int]):
        """Replace the deck with the provided cards in shuffled order."""
        self.cards = random.shuffle(cards)
