from pathlib import Path

from game.card_mapper import CardMapper
from game.cards import Deck
from game.hand import Hand
from game.settings import GameConfig, load_game_config


def main():
    # read game config
    config_path = Path("src/game/configs/general.toml")
    game_config: GameConfig = load_game_config(config_path)
    # initialize drawing deck
    deck: Deck = Deck.initialize_deck()

    # initialize discard
    discard_deck: Deck = deck.initialize_discard_deck()

    # initialize players
    players: list[Hand] = [Hand() for _ in range(game_config.number_of_players)]

    # give first cards
    for _ in range(game_config.initial_cards):
        for player in players:
            player.add_card(deck.draw())

    print(deck.number_of_cards)

    for player in players:
        current_indexes = player.card_indices()
        current_hand = [
            CardMapper.map_card(card_index) for card_index in current_indexes
        ]
        print(current_hand)


if __name__ == "__main__":
    main()
