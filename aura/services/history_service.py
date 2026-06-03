class HistoryService:
    def __init__(self) -> None:
        self.scan_history = {}
        self.download_history = {}

    async def get_scan_history(
        self,
        limit: int = 50,
        offset: int = 0
    ) -> list:
        records = list(
            self.scan_history.values()
        )

        return records[
            offset:
            offset + limit
        ]

    async def get_download_history(
        self,
        limit: int = 50,
        offset: int = 0
    ) -> list:
        records = list(
            self.download_history.values()
        )

        return records[
            offset:
            offset + limit
        ]

    async def get_scan_record(
        self,
        scan_id: str
    ) -> dict:
        return self.scan_history.get(
            scan_id,
            {
                "error":
                    "Scan record not found"
            }
        )

    async def get_download_record(
        self,
        download_id: str
    ) -> dict:
        return self.download_history.get(
            download_id,
            {
                "error":
                    "Download record not found"
            }
        )

    async def add_scan_record(
        self,
        scan_id: str,
        data: dict
    ) -> None:
        self.scan_history[
            scan_id
        ] = data

    async def add_download_record(
        self,
        download_id: str,
        data: dict
    ) -> None:
        self.download_history[
            download_id
        ] = data

    async def delete_scan_record(
        self,
        scan_id: str
    ) -> dict:
        removed = (
            self.scan_history.pop(
                scan_id,
                None
            )
        )

        return {
            "deleted":
                removed is not None
        }

    async def delete_download_record(
        self,
        download_id: str
    ) -> dict:
        removed = (
            self.download_history.pop(
                download_id,
                None
            )
        )

        return {
            "deleted":
                removed is not None
        }

    async def clear_history(
        self
    ) -> dict:
        scan_count = len(
            self.scan_history
        )

        download_count = len(
            self.download_history
        )

        self.scan_history.clear()
        self.download_history.clear()

        return {
            "cleared_scans":
                scan_count,
            "cleared_downloads":
                download_count
        }