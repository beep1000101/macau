import numpy as np
from numpy.typing import NDArray


def legal_moves(
    current_hand: NDArray[np.int8],
    top_card: int,
) -> NDArray[np.int8]:
    """Return a vector marking cards matching the top card's rank or suit."""
    card_matrix = np.zeros(52, dtype=np.int8).reshape(4, 13)
    valid_rank, valid_suit = divmod(top_card, 4)
    card_matrix[valid_suit, :] = 1
    card_matrix[:, valid_rank] = 1

    valid_moves = current_hand * card_matrix.T.flatten()

    return valid_moves
