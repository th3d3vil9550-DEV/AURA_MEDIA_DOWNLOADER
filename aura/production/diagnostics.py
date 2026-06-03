import platform
import sys
from pathlib import Path

from production.healthcheck import (
    HealthCheck
)


class Diagnostics:
    def __init__(
        self
    ) -> None:
        self.healthcheck = (
            HealthCheck()
        )

    def generate_report(
        self
    ) -> dict:
        return {
            "platform":
                platform.platform(),
            "python_version":
                sys.version,
            "working_directory":
                str(
                    Path.cwd()
                ),
            "health":
                self.healthcheck.run(),
            "environment":
                self._environment()
        }

    def _environment(
        self
    ) -> dict:
        return {
            "machine":
                platform.machine(),
            "processor":
                platform.processor(),
            "system":
                platform.system(),
            "release":
                platform.release()
        }

    def summary(
        self
    ) -> str:
        report = (
            self.generate_report()
        )

        return (
            f"Platform: "
            f"{report['platform']}\n"
            f"System: "
            f"{report['environment']['system']}\n"
            f"Healthy: "
            f"{report['health']['healthy']}"
        )