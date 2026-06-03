import subprocess
import sys
from pathlib import Path


class AuraLauncher:
    def __init__(
        self
    ) -> None:
        self.project_root = (
            Path(__file__)
            .parent
        )

    def launch(
        self
    ) -> int:
        main_file = (
            self.project_root
            / "main.py"
        )

        process = subprocess.run(
            [
                sys.executable,
                str(main_file)
            ]
        )

        return (
            process.returncode
        )


def main() -> int:
    launcher = (
        AuraLauncher()
    )

    return launcher.launch()


if __name__ == "__main__":
    raise SystemExit(
        main()
    )