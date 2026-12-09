from game_state import GameState
from strategy_engine import StrategyEngine


def run_analysis():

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
        enemy_troops=[
            "Mini P.E.K.K.A"
        ]
    )

    engine = StrategyEngine()

    result = engine.evaluate(game)

    print("\n===== CLASH AI =====")

    print("Status:", result["status"])

    print(
        "Best recommendation:",
        result["best_recommendation"]
    )

    print("\nAll recommendations:")

    for item in result["all_recommendations"]:
        print(item)


if __name__ == "__main__":
    run_analysis()
