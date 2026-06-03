from database.database import Database

from services.scan_service import (
    ScanService
)
from services.download_service import (
    DownloadService
)
from services.history_service import (
    HistoryService
)
from services.settings_service import (
    SettingsService
)
from services.browser_service import (
    BrowserService
)
from services.evidence_service import (
    EvidenceService
)
from services.device_capability_service import (
    DeviceCapabilityService
)


class ServiceRegistry:
    def __init__(
        self
    ) -> None:
        self.database = Database()

        self.services = {}

    def initialize(
        self
    ) -> None:
        self.database.initialize()

        self.services = {
            "scan":
                ScanService(),
            "download":
                DownloadService(),
            "history":
                HistoryService(),
            "settings":
                SettingsService(),
            "browser":
                BrowserService(),
            "evidence":
                EvidenceService(),
            "device":
                DeviceCapabilityService()
        }

    def get(
        self,
        service_name: str
    ):
        return self.services.get(
            service_name
        )

    def register(
        self,
        name: str,
        service
    ) -> None:
        self.services[
            name
        ] = service

    def shutdown(
        self
    ) -> None:
        self.database.close()

        self.services.clear()