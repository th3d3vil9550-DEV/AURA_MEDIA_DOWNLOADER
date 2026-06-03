import os
import platform
import sys


class EnvironmentValidator:
    MIN_PYTHON_MAJOR = 3
    MIN_PYTHON_MINOR = 11

    def validate(
        self
    ) -> dict:
        checks = {
            "python_version":
                self._validate_python(),
            "operating_system":
                self._validate_os(),
            "environment":
                self._validate_environment()
        }

        return {
            "valid": all(
                checks.values()
            ),
            "checks": checks
        }

    def _validate_python(
        self
    ) -> bool:
        version = sys.version_info

        return (
            version.major
            >= self.MIN_PYTHON_MAJOR
            and
            version.minor
            >= self.MIN_PYTHON_MINOR
        )

    def _validate_os(
        self
    ) -> bool:
        supported = {
            "Windows",
            "Linux",
            "Darwin"
        }

        return (
            platform.system()
            in supported
        )

    def _validate_environment(
        self
    ) -> bool:
        try:
            os.environ.copy()
            return True

        except Exception:
            return False

    def summary(
        self
    ) -> dict:
        return {
            "platform":
                platform.platform(),
            "python":
                sys.version,
            "valid":
                self.validate()[
                    "valid"
                ]
        }