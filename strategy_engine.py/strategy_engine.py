from game_state import GameState


CARD_COSTS = {
    "Knight": 3,
    "Fireball": 4,
    "Valkyrie": 4,
    "Arrows": 3,
    "Mini P.E.K.K.A": 4,
    "Musketeer": 4,
    "Giant": 5,
    "Skeletons": 1,
    "Zap": 2,
    "Hog Rider": 4
}


class StrategyEngine:

    def evaluate(self, state: GameState):

        state.validate()

        results = []

        for card in state.hand_cards:

            cost = CARD_COSTS.get(card)

            if cost is None:
                continue

            if cost > state.my_elixir:
                continue

            score = 0
            reasons = []

            # مدیریت الکسیر
            if state.my_elixir - cost >= 2:
                score += 2
                reasons.append("Elixir reserve")

            # وضعیت دفاع
            if state.enemy_troops:
                score += 3
                reasons.append("Enemy troops detected")

            # وضعیت برج خودی
            if state.my_tower_hp < 1500:
                score += 2
                reasons.append("Tower needs attention")

            # اختلاف الکسیر
            if state.my_elixir > state.opponent_elixir:
                score += 1
                reasons.append("Elixir advantage")

            results.append({
                "card": card,
                "cost": cost,
                "score": score,
                "reasons": reasons
            })

        results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return {
            "status": "analyzed",
            "best_recommendation": (
                results[0] if results else None
            ),
            "all_recommendations": results
        }


if __name__ == "__main__":

    game = GameState(
        my_elixir=7,
        opponent_elixir=5,
        my_tower_hp=3000,
        opponent_tower_hp=2800,
        hand_cards=[
            "Knight",
            "Fireball",
            "Valkyrie",
            "Arrows"
        ],
        enemy_troops=["Mini P.E.K.K.A"]
    )

    engine = StrategyEngine()

    print(engine.evaluate(game))
