from datetime import timezone
from datetime import datetime
from pathlib import Path
import json

from app.config import settings


class ReportGenerator:
    async def generate_scan_report(
        self,
        scan_result: dict,
        filename: str | None = None
    ) -> Path:
        if not filename:
            filename = (
                f"scan_report_"
                f"{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json"
            )

        report_path = (
            settings.REPORT_DIR / filename
        )

        report_data = {
            "report_type": "scan",
            "generated_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "data": scan_result
        }

        with open(
            report_path,
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                report_data,
                file,
                indent=4,
                ensure_ascii=False
            )

        return report_path

    async def generate_download_report(
        self,
        download_result: dict,
        filename: str | None = None
    ) -> Path:
        if not filename:
            filename = (
                f"download_report_"
                f"{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json"
            )

        report_path = (
            settings.REPORT_DIR / filename
        )

        report_data = {
            "report_type": "download",
            "generated_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "data": download_result
        }

        with open(
            report_path,
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                report_data,
                file,
                indent=4,
                ensure_ascii=False
            )

        return report_path

    async def generate_forensic_report(
        self,
        evidence: dict,
        chain_of_custody: list,
        filename: str | None = None
    ) -> Path:
        if not filename:
            filename = (
                f"forensic_report_"
                f"{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json"
            )

        report_path = (
            settings.REPORT_DIR / filename
        )

        report_data = {
            "report_type": "forensic",
            "generated_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "evidence": evidence,
            "chain_of_custody": chain_of_custody
        }

        with open(
            report_path,
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                report_data,
                file,
                indent=4,
                ensure_ascii=False
            )

        return report_path

    async def generate_summary(
        self,
        reports: list[dict]
    ) -> dict:
        return {
            "total_reports": len(reports),
            "generated_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "reports": reports
        }