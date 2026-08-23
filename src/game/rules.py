from collections.abc import Callable
from functools import wraps
from typing import Final

import numpy as np
from numpy.typing import NDArray

QUEEN_RANK: Final[int] = 10


def queen_exception(
    func: Callable[[NDArray[np.int8], int], NDArray[np.int8]],
) -> Callable[[NDArray[np.int8], int], NDArray[np.int8]]:
    """Allow any card to be played when the top card is a Queen."""

    @wraps(func)
    def inner(
        current_hand: NDArray[np.int8],
        top_card: int,
    ) -> NDArray[np.int8]:
        _, top_card_rank = divmod(top_card, 13)
        if top_card_rank == QUEEN_RANK:
            return current_hand

        return func(current_hand, top_card)

    return inner


@queen_exception
def legal_moves(
    current_hand: NDArray[np.int8],
    top_card: int,
) -> NDArray[np.int8]:
    """Return a vector marking cards matching the top card's rank or suit.

    Parameters
    ----------
    current_hand : NDArray[np.int8]
        Four-by-thirteen card-presence vector flattened in suit-major order.
    top_card : int
        Index of the card on top of the discard pile.

    Returns
    -------
    NDArray[np.int8]
        Card-presence vector containing only legal moves.
    """
    card_matrix = np.zeros(52, dtype=np.int8).reshape(4, 13)
    valid_suit, valid_rank = divmod(top_card, 13)
    card_matrix[valid_suit, :] = 1
    card_matrix[:, valid_rank] = 1

    valid_moves = current_hand * card_matrix.flatten()

    return valid_moves
