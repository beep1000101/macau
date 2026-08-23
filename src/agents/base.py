from typing import Protocol

import numpy as np
from numpy.typing import NDArray

DRAW_ACTION = 52


class Brain(Protocol):
    """Protocol implemented by agents that choose game actions."""

    def select_move(self, legal_moves: NDArray[np.int8]) -> int:
        """Choose a card index or game action.

        Parameters
        ----------
        legal_moves : NDArray[np.int8]
            One-dimensional mask of legal card actions.

        Returns
        -------
        int
            The selected card index or game action.
        """
        ...
