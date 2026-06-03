from models.scan_result import (
    ScanResult
)

from models.media_asset import (
    MediaAsset
)


class MediaPipeline:
    def __init__(
        self
    ) -> None:
        pass

    async def process(
        self,
        scan_result: ScanResult
    ) -> ScanResult:
        media_assets = (
            self._deduplicate(
                scan_result.media_assets
            )
        )

        media_assets = (
            self._sort_by_confidence(
                media_assets
            )
        )

        scan_result.media_assets = (
            media_assets
        )

        scan_result.calculate_confidence()

        scan_result.calculate_statistics()

        return scan_result

    def _deduplicate(
        self,
        media_assets: list[
            MediaAsset
        ]
    ) -> list[MediaAsset]:
        seen = set()

        unique_assets = []

        for asset in media_assets:
            key = (
                asset.url,
                asset.media_type
            )

            if key in seen:
                continue

            seen.add(key)

            unique_assets.append(
                asset
            )

        return unique_assets

    def _sort_by_confidence(
        self,
        media_assets: list[
            MediaAsset
        ]
    ) -> list[MediaAsset]:
        return sorted(
            media_assets,
            key=lambda asset:
            asset.confidence,
            reverse=True
        )

    def best_candidate(
        self,
        scan_result: ScanResult
    ) -> MediaAsset | None:
        if not scan_result.media_assets:
            return None

        return max(
            scan_result.media_assets,
            key=lambda asset:
            asset.confidence
        )