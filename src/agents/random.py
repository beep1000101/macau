import random

import numpy as np
from numpy.typing import NDArray


class IdiotBrain:
    """Choose randomly from legal cards or the draw action."""

    DRAW_ACTION = 52

    def select_move(self, legal_moves: NDArray[np.int8]) -> int:
        """Return a random legal card index or the draw action."""
        possible_moves = np.flatnonzero(legal_moves).tolist()
        possible_moves.append(self.DRAW_ACTION)
        return random.choice(possible_moves)
