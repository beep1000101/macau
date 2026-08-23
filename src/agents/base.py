from typing import Protocol

import numpy as np
from numpy.typing import NDArray


class Brain(Protocol):
    def select_move(self, legal_moves: NDArray[np.int8]) -> int:
        """Choose a card index or a game action."""
        ...
