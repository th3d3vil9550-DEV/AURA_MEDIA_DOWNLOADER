from runtime.application_context import (
    ApplicationContext
)

from runtime.application_state import (
    ApplicationState
)

from startup.startup_checks import (
    StartupChecks
)

from startup.environment_validator import (
    EnvironmentValidator
)


class LifecycleManager:
    def __init__(
        self
    ) -> None:
        self.context = (
            ApplicationContext()
        )

        self.state = (
            ApplicationState()
        )

        self.startup_checks = (
            StartupChecks()
        )

        self.environment_validator = (
            EnvironmentValidator()
        )

    def start(
        self
    ) -> dict:
        environment = (
            self.environment_validator
            .validate()
        )

        if not environment[
            "valid"
        ]:
            return {
                "success": False,
                "error":
                    "Environment validation failed",
                "details":
                    environment
            }

        startup = (
            self.startup_checks
            .run()
        )

        if not startup[
            "ready"
        ]:
            return {
                "success": False,
                "error":
                    "Startup checks failed",
                "details":
                    startup
            }

        self.context.initialize()

        self.state.mark_initialized()

        self.state.mark_running()

        return {
            "success": True
        }

    def stop(
        self
    ) -> None:
        self.state.mark_stopped()

        self.context.shutdown()

    def status(
        self
    ) -> dict:
        return {
            "state":
                self.state.to_dict()
        }