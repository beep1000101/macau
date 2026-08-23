import numpy as np


class Hand:
    def __init__(self) -> None:
        self.cards = np.zeros(shape=52, dtype=int)

    def add_card(self, card_index: int) -> None:
        self.cards[card_index] = 1

    def pop_card(self, card_index: int) -> int:
        popped_card = self.cards[card_index]
        self.cards[card_index] = 0
        return popped_card

    @property
    def show_hand(self) -> np.array:
        return self.cards
