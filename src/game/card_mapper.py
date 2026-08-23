from enum import StrEnum
from typing import ClassVar

__all__ = ["CardMapper", "Cards"]


class Cards(StrEnum):
    """Names for the cards in a standard 52-card deck."""

    TWO_OF_CLUBS = "2 of clubs"
    THREE_OF_CLUBS = "3 of clubs"
    FOUR_OF_CLUBS = "4 of clubs"
    FIVE_OF_CLUBS = "5 of clubs"
    SIX_OF_CLUBS = "6 of clubs"
    SEVEN_OF_CLUBS = "7 of clubs"
    EIGHT_OF_CLUBS = "8 of clubs"
    NINE_OF_CLUBS = "9 of clubs"
    TEN_OF_CLUBS = "10 of clubs"
    JACK_OF_CLUBS = "jack of clubs"
    QUEEN_OF_CLUBS = "queen of clubs"
    KING_OF_CLUBS = "king of clubs"
    ACE_OF_CLUBS = "ace of clubs"
    TWO_OF_DIAMONDS = "2 of diamonds"
    THREE_OF_DIAMONDS = "3 of diamonds"
    FOUR_OF_DIAMONDS = "4 of diamonds"
    FIVE_OF_DIAMONDS = "5 of diamonds"
    SIX_OF_DIAMONDS = "6 of diamonds"
    SEVEN_OF_DIAMONDS = "7 of diamonds"
    EIGHT_OF_DIAMONDS = "8 of diamonds"
    NINE_OF_DIAMONDS = "9 of diamonds"
    TEN_OF_DIAMONDS = "10 of diamonds"
    JACK_OF_DIAMONDS = "jack of diamonds"
    QUEEN_OF_DIAMONDS = "queen of diamonds"
    KING_OF_DIAMONDS = "king of diamonds"
    ACE_OF_DIAMONDS = "ace of diamonds"
    TWO_OF_HEARTS = "2 of hearts"
    THREE_OF_HEARTS = "3 of hearts"
    FOUR_OF_HEARTS = "4 of hearts"
    FIVE_OF_HEARTS = "5 of hearts"
    SIX_OF_HEARTS = "6 of hearts"
    SEVEN_OF_HEARTS = "7 of hearts"
    EIGHT_OF_HEARTS = "8 of hearts"
    NINE_OF_HEARTS = "9 of hearts"
    TEN_OF_HEARTS = "10 of hearts"
    JACK_OF_HEARTS = "jack of hearts"
    QUEEN_OF_HEARTS = "queen of hearts"
    KING_OF_HEARTS = "king of hearts"
    ACE_OF_HEARTS = "ace of hearts"
    TWO_OF_SPADES = "2 of spades"
    THREE_OF_SPADES = "3 of spades"
    FOUR_OF_SPADES = "4 of spades"
    FIVE_OF_SPADES = "5 of spades"
    SIX_OF_SPADES = "6 of spades"
    SEVEN_OF_SPADES = "7 of spades"
    EIGHT_OF_SPADES = "8 of spades"
    NINE_OF_SPADES = "9 of spades"
    TEN_OF_SPADES = "10 of spades"
    JACK_OF_SPADES = "jack of spades"
    QUEEN_OF_SPADES = "queen of spades"
    KING_OF_SPADES = "king of spades"
    ACE_OF_SPADES = "ace of spades"


class CardMapper:
    """Translate between deck indices and human-readable card names."""

    MAPPING: ClassVar[dict[int, str]] = {
        index: card.value for index, card in enumerate(Cards)
    }
    REVERSE_MAPPING: ClassVar[dict[str, int]] = {
        card_name: index for index, card_name in MAPPING.items()
    }

    @classmethod
    def map_card(cls, card_index: int) -> str:
        """Return the card name for a deck index.

        Parameters
        ----------
        card_index : int
            Zero-based index of the card.

        Returns
        -------
        str
            Human-readable card name.
        """
        return cls.MAPPING[card_index]

    @classmethod
    def map_name(cls, card_name: str) -> int:
        """Return the deck index for a card name.

        Parameters
        ----------
        card_name : str
            Human-readable card name.

        Returns
        -------
        int
            Zero-based card index.
        """
        return cls.REVERSE_MAPPING[card_name]
