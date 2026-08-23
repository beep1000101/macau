from dataclasses import dataclass
from pathlib import Path
from typing import Any

from core.toml import load_toml

__all__ = ["GameConfig", "load_game_config"]


@dataclass(frozen=True, slots=True)
class GameConfig:
    """Game settings loaded from the TOML configuration.

    Attributes
    ----------
    number_of_players : int
        Number of players participating in a game.
    initial_cards : int
        Number of cards dealt to each player at the start.
    """

    number_of_players: int
    initial_cards: int


def load_game_config(path: str | Path) -> GameConfig:
    """Read and validate game settings from a TOML file.

    Parameters
    ----------
    path : str or pathlib.Path
        Path to the TOML configuration file.

    Returns
    -------
    GameConfig
        Validated game settings.

    Raises
    ------
    TypeError
        If the game table or one of its values has an invalid type.
    ValueError
        If a numeric setting is less than one.
    """
    document = load_toml(path)
    game_section: Any = document.get("game")

    if not isinstance(game_section, dict):
        raise TypeError("Configuration must contain a [game] table.")

    number_of_players = game_section.get("number_of_players")
    initial_cards = game_section.get("initial_cards")

    if not isinstance(number_of_players, int) or isinstance(number_of_players, bool):
        raise TypeError("game.number_of_players must be an integer.")
    if not isinstance(initial_cards, int) or isinstance(initial_cards, bool):
        raise TypeError("game.initial_cards must be an integer.")
    if number_of_players < 1:
        raise ValueError("game.number_of_players must be positive.")
    if initial_cards < 1:
        raise ValueError("game.initial_cards must be positive.")

    return GameConfig(
        number_of_players=number_of_players,
        initial_cards=initial_cards,
    )
