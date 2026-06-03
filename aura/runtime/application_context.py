from bootstrap.application_bootstrap import (
    ApplicationBootstrap
)


class ApplicationContext:
    def __init__(
        self
    ) -> None:
        self.bootstrap = (
            ApplicationBootstrap()
        )

        self.metadata = {}

    def initialize(
        self
    ) -> None:
        self.bootstrap.initialize()

    def service_registry(
        self
    ):
        return (
            self.bootstrap
            .get_service_registry()
        )

    def skill_registry(
        self
    ):
        return (
            self.bootstrap
            .get_skill_registry()
        )

    def downloader_registry(
        self
    ):
        return (
            self.bootstrap
            .get_downloader_registry()
        )

    def set(
        self,
        key: str,
        value
    ) -> None:
        self.metadata[key] = value

    def get(
        self,
        key: str,
        default=None
    ):
        return self.metadata.get(
            key,
            default
        )

    def shutdown(
        self
    ) -> None:
        self.bootstrap.shutdown()