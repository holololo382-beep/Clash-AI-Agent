from dataclasses import dataclass, field
from typing import List


@dataclass
class GameState:

    my_elixir: float = 0.0
    opponent_elixir: float = 0.0

    my_tower_hp: int = 0
    opponent_tower_hp: int = 0

    hand_cards: List[str] = field(default_factory=list)
    friendly_troops: List[str] = field(default_factory=list)
    enemy_troops: List[str] = field(default_factory=list)

    game_time: int = 0
    is_overtime: bool = False

    def validate(self):

        if not 0 <= self.my_elixir <= 10:
            raise ValueError("Invalid player elixir")

        if not 0 <= self.opponent_elixir <= 10:
            raise ValueError("Invalid opponent elixir")

        if self.game_time < 0:
            raise ValueError("Invalid game time")

        return True

    def to_dict(self):

        self.validate()

        return {
            "my_elixir": self.my_elixir,
            "opponent_elixir": self.opponent_elixir,
            "my_tower_hp": self.my_tower_hp,
            "opponent_tower_hp": self.opponent_tower_hp,
            "hand_cards": self.hand_cards,
            "friendly_troops": self.friendly_troops,
            "enemy_troops": self.enemy_troops,
            "game_time": self.game_time,
            "is_overtime": self.is_overtime
        }


if __name__ == "__main__":

    game = GameState(
        my_elixir=7,
        opponent_elixir=5,
        my_tower_hp=3000,
        opponent_tower_hp=2800,
        hand_cards=["Knight", "Fireball"],
        enemy_troops=["Mini P.E.K.K.A"]
    )

    print(game.to_dict())
