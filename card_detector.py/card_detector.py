from dataclasses import dataclass
from typing import List


@dataclass
class Card:
    name: str
    confidence: float


class CardDetector:

    def detect(self, predictions: List[dict]):

        detected_cards = []

        for item in predictions:

            name = item.get("name")
            confidence = float(item.get("confidence", 0))

            if not name:
                continue

            if confidence < 0.70:
                continue

            detected_cards.append(
                Card(
                    name=name,
                    confidence=confidence
                )
            )

        return detected_cards


if __name__ == "__main__":

    detector = CardDetector()

    sample = [
        {"name": "Knight", "confidence": 0.98},
        {"name": "Fireball", "confidence": 0.95},
        {"name": "Unknown", "confidence": 0.30}
    ]

    print(detector.detect(sample))
