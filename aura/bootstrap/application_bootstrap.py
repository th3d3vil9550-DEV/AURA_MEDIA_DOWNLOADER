from bootstrap.service_registry import (
    ServiceRegistry
)
from bootstrap.skill_registry import (
    SkillRegistry
)
from bootstrap.downloader_registry import (
    DownloaderRegistry
)


class ApplicationBootstrap:
    def __init__(
        self
    ) -> None:
        self.service_registry = (
            ServiceRegistry()
        )

        self.skill_registry = (
            SkillRegistry()
        )

        self.downloader_registry = (
            DownloaderRegistry()
        )

        self.initialized = False

    def initialize(
        self
    ) -> None:
        if self.initialized:
            return

        self.service_registry.initialize()

        self.skill_registry.initialize()

        self.downloader_registry.initialize()

        self.initialized = True

    def get_service_registry(
        self
    ) -> ServiceRegistry:
        return self.service_registry

    def get_skill_registry(
        self
    ) -> SkillRegistry:
        return self.skill_registry

    def get_downloader_registry(
        self
    ) -> DownloaderRegistry:
        return self.downloader_registry

    def shutdown(
        self
    ) -> None:
        self.service_registry.shutdown()

        self.initialized = False