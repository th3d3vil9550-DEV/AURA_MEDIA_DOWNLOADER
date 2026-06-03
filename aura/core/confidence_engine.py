from app.constants import ConfidenceLevel


class ConfidenceEngine:
    def calculate_media_confidence(
        self,
        signals: dict
    ) -> float:
        score = 0.0

        if signals.get("network_match"):
            score += 40

        if signals.get("manifest_detected"):
            score += 25

        if signals.get("video_tag_found"):
            score += 15

        if signals.get("player_detected"):
            score += 10

        if signals.get("iframe_detected"):
            score += 5

        if signals.get("ui_video_indicators"):
            score += 5

        return min(score, 100.0)

    def confidence_level(
        self,
        score: float
    ) -> ConfidenceLevel:
        if score >= 90:
            return ConfidenceLevel.VERY_HIGH

        if score >= 75:
            return ConfidenceLevel.HIGH

        if score >= 50:
            return ConfidenceLevel.MEDIUM

        if score >= 25:
            return ConfidenceLevel.LOW

        return ConfidenceLevel.VERY_LOW

    def aggregate_scores(
        self,
        scores: list[float]
    ) -> float:
        if not scores:
            return 0.0

        return round(
            sum(scores) / len(scores),
            2
        )

    def normalize(
        self,
        value: float,
        minimum: float,
        maximum: float
    ) -> float:
        if maximum == minimum:
            return 0.0

        return (
            (value - minimum)
            / (maximum - minimum)
        ) * 100