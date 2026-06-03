import json
from pathlib import Path


class ResumeManager:
    def create_checkpoint(
        self,
        checkpoint_file: Path,
        data: dict
    ) -> None:
        checkpoint_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            checkpoint_file,
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                data,
                file,
                indent=4
            )

    def load_checkpoint(
        self,
        checkpoint_file: Path
    ) -> dict | None:
        if not checkpoint_file.exists():
            return None

        try:
            with open(
                checkpoint_file,
                "r",
                encoding="utf-8"
            ) as file:
                return json.load(file)

        except Exception:
            return None

    def delete_checkpoint(
        self,
        checkpoint_file: Path
    ) -> None:
        if checkpoint_file.exists():
            checkpoint_file.unlink()

    def checkpoint_exists(
        self,
        checkpoint_file: Path
    ) -> bool:
        return checkpoint_file.exists()

    def update_progress(
        self,
        checkpoint_file: Path,
        downloaded_bytes: int,
        total_bytes: int
    ) -> None:
        checkpoint = (
            self.load_checkpoint(
                checkpoint_file
            )
            or {}
        )

        checkpoint[
            "downloaded_bytes"
        ] = downloaded_bytes

        checkpoint[
            "total_bytes"
        ] = total_bytes

        checkpoint[
            "progress"
        ] = (
            round(
                (
                    downloaded_bytes
                    /
                    max(
                        total_bytes,
                        1
                    )
                )
                * 100,
                2
            )
        )

        self.create_checkpoint(
            checkpoint_file,
            checkpoint
        )

    def get_progress(
        self,
        checkpoint_file: Path
    ) -> float:
        checkpoint = (
            self.load_checkpoint(
                checkpoint_file
            )
        )

        if not checkpoint:
            return 0.0

        return float(
            checkpoint.get(
                "progress",
                0.0
            )
        )