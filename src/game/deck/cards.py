import random


class Deck:
    def __init__(self):
        self.cards = list(range(52))

    def shuffle(self):
        self.cards = random.shuffle(self.cards)

    def draw(self):
        return self.cards.pop()

    def reinitialize(self, cards: list[int]):
        self.cards = random.shuffle(cards)
