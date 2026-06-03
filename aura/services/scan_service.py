import asyncio
from app.logging_config import get_logger
from browser.browser_manager import BrowserManager
from models.media_asset import MediaAsset
from models.scan_result import ScanResult

logger = get_logger(__name__)


class ScanService:
    def __init__(self) -> None:
        self.browser_manager = BrowserManager()
        self.scan_results: dict = {}

    async def start_scan(self, scan_id: str, url: str) -> dict:
        try:
            await self.browser_manager.start()

            # Full scan runs in dedicated thread, returns plain dicts
            raw = await self.browser_manager.full_scan(url)

            if "error" in raw:
                self.scan_results[scan_id] = {
                    "scan_id": scan_id,
                    "url": url,
                    "status": "failed",
                    "error": raw["error"],
                    "media_assets": [],
                    "confidence": 0,
                    "statistics": {
                        "media_count": 0,
                        "skill_count": 0,
                        "successful_skills": 0,
                    },
                }
                return {"scan_id": scan_id, "status": "failed"}

            # Build ScanResult from plain dicts
            scan_result = ScanResult(url=url)
            for asset_dict in raw.get("media_assets", []):
                asset = MediaAsset(
                    url=asset_dict["url"],
                    source=asset_dict.get("source", "unknown"),
                    media_type=asset_dict.get("media_type", "unknown"),
                    confidence=asset_dict.get("confidence", 50.0),
                )
                asset.downloadable = asset_dict.get("downloadable", True)
                asset.verified = asset_dict.get("verified", False)
                scan_result.add_media(asset)

            scan_result.calculate_confidence()
            scan_result.calculate_statistics()

            self.scan_results[scan_id] = scan_result

            logger.info(
                "Scan %s complete — %d assets found",
                scan_id, len(scan_result.media_assets)
            )

            return {
                "scan_id": scan_id,
                "status": "completed",
                "media_count": len(scan_result.media_assets),
            }

        except Exception as exc:
            logger.exception("Scan failed for %s", url, exc_info=exc)
            self.scan_results[scan_id] = {
                "scan_id": scan_id,
                "url": url,
                "status": "failed",
                "error": str(exc),
                "media_assets": [],
                "confidence": 0,
                "statistics": {"media_count": 0, "skill_count": 0, "successful_skills": 0},
            }
            return {"scan_id": scan_id, "status": "failed", "error": str(exc)}

    async def get_scan_result(self, scan_id: str) -> dict:
        result = self.scan_results.get(scan_id)
        if not result:
            return {"scan_id": scan_id, "status": "scanning"}

        # Already a plain dict (failed case) or ScanResult
        if isinstance(result, dict):
            return result

        return result.to_dict()

    async def get_detected_media(self, scan_id: str) -> list[dict]:
        result = self.scan_results.get(scan_id)
        if not result:
            return []
        if isinstance(result, dict):
            return result.get("media_assets", [])
        return [m.to_dict() for m in result.media_assets]

    async def delete_scan(self, scan_id: str) -> dict:
        removed = self.scan_results.pop(scan_id, None)
        return {"deleted": removed is not None}

    async def shutdown(self) -> None:
        await self.browser_manager.stop()
