from dataclasses import dataclass
from typing import List, Optional


@dataclass
class GameState:
    my_elixir: float
    opponent_elixir: float
    my_tower_hp: int
    opponent_tower_hp: int
    hand_cards: List[str]
    enemy_troops: List[str]


class GameAnalyzer:

    def analyze(self, state: GameState):

        if not 0 <= state.my_elixir <= 10:
            raise ValueError("Invalid elixir value")

        if not 0 <= state.opponent_elixir <= 10:
            raise ValueError("Invalid opponent elixir")

        if not state.hand_cards:
            return {
                "status": "waiting",
                "recommendation": None
            }

        recommendations = []

        for card in state.hand_cards:
            score = 0

            if state.enemy_troops:
                score += 3

            if state.my_elixir >= 5:
                score += 2

            if state.my_tower_hp < 1500:
                score += 1

            recommendations.append({
                "card": card,
                "score": score
            })

        recommendations.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return {
            "status": "analyzed",
            "best_card": recommendations[0]["card"],
            "recommendations": recommendations
        }


if __name__ == "__main__":

    analyzer = GameAnalyzer()

    game = GameState(
        my_elixir=7,
        opponent_elixir=5,
        my_tower_hp=3000,
        opponent_tower_hp=2800,
        hand_cards=["Knight", "Fireball", "Valkyrie", "Arrows"],
        enemy_troops=["Mini P.E.K.K.A"]
    )

    result = analyzer.analyze(game)

    print(result)
