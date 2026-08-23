import numpy as np
from numpy.typing import NDArray


def legal_moves(
    current_hand: NDArray[np.int8],
    top_card: int,
) -> NDArray[np.int8]:
    card_matrix = np.zeros(52).reshape(4, -1)
    valid_row, valid_column = divmod(top_card, 13)
    card_matrix[valid_row, :] = 1
    card_matrix[:, valid_column] = 1

    valid_moves = current_hand * card_matrix.flatten()

    return valid_moves
