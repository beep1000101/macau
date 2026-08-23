from pathlib import Path

from agents.random import IdiotBrain
from core.logger import configure_logging
from game.hand import Hand
from game.macau_round import MacauRound
from game.player import Player
from game.settings import GameConfig, load_game_config


def main() -> None:
    """Run a configured sample round and write its events to a log file."""
    configure_logging("logs/macau.log")
    # read game config
    config_path = Path("src/game/configs/general.toml")
    game_config: GameConfig = load_game_config(config_path)
    players: list[Player] = [
        Player(player_number=index, hand=Hand(), brain=IdiotBrain())
        for index, _ in enumerate(range(game_config.number_of_players))
    ]
    macau_round = MacauRound(game_config=game_config, players=players)

    macau_round.play()


if __name__ == "__main__":
    main()
