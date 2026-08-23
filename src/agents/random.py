import random

import numpy as np
from numpy.typing import NDArray

from agents.base import DRAW_ACTION


class IdiotBrain:
    """Choose randomly from legal cards or the draw action."""

    def select_move(self, legal_moves: NDArray[np.int8]) -> int:
        """Return a random legal card index or the draw action.

        Parameters
        ----------
        legal_moves : NDArray[np.int8]
            One-dimensional mask of legal card actions.

        Returns
        -------
        int
            A randomly selected legal card index or ``DRAW_ACTION``.
        """
        possible_moves = np.flatnonzero(legal_moves).tolist()
        possible_moves.append(DRAW_ACTION)
        return random.choice(possible_moves)
