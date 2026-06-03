import hashlib
from typing import Any

from app.logging_config import get_logger


logger = get_logger(__name__)


class FingerprintEngine:
    def generate_signature(
        self,
        website_profile: dict[str, Any]
    ) -> str:
        components = [
            str(website_profile.get("player", "")),
            str(website_profile.get("framework", "")),
            str(website_profile.get("contains_iframes", False)),
            str(website_profile.get("contains_video", False)),
            str(website_profile.get("uses_mse", False)),
            str(website_profile.get("uses_hls", False)),
            str(website_profile.get("uses_dash", False))
        ]

        raw_signature = "|".join(components)

        return hashlib.sha256(
            raw_signature.encode("utf-8")
        ).hexdigest()

    def build_profile(
        self,
        *,
        player: str | None = None,
        framework: str | None = None,
        contains_iframes: bool = False,
        contains_video: bool = False,
        uses_mse: bool = False,
        uses_hls: bool = False,
        uses_dash: bool = False
    ) -> dict[str, Any]:
        profile = {
            "player": player,
            "framework": framework,
            "contains_iframes": contains_iframes,
            "contains_video": contains_video,
            "uses_mse": uses_mse,
            "uses_hls": uses_hls,
            "uses_dash": uses_dash
        }

        profile["signature"] = self.generate_signature(
            profile
        )

        return profile

    def compare_profiles(
        self,
        profile_a: dict[str, Any],
        profile_b: dict[str, Any]
    ) -> float:
        matches = 0
        total = 0

        keys = [
            "player",
            "framework",
            "contains_iframes",
            "contains_video",
            "uses_mse",
            "uses_hls",
            "uses_dash"
        ]

        for key in keys:
            total += 1

            if profile_a.get(key) == profile_b.get(key):
                matches += 1

        if total == 0:
            return 0.0

        return round(
            (matches / total) * 100,
            2
        )

    def is_known_pattern(
        self,
        profile: dict[str, Any],
        fingerprints: list[dict[str, Any]]
    ) -> bool:
        signature = profile.get("signature")

        for item in fingerprints:
            if item.get("signature") == signature:
                return True

        return False

    def get_best_match(
        self,
        profile: dict[str, Any],
        fingerprints: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        best_match = None
        highest_score = 0.0

        for candidate in fingerprints:
            score = self.compare_profiles(
                profile,
                candidate
            )

            if score > highest_score:
                highest_score = score
                best_match = candidate

        if best_match:
            logger.info(
                "Fingerprint match found: %.2f%%",
                highest_score
            )

        return best_match