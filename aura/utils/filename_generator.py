import re
from pathlib import Path
from uuid import uuid4


class FilenameGenerator:
    INVALID_CHARS = re.compile(
        r'[<>:"/\\|?*\x00-\x1F]'
    )

    def sanitize(
        self,
        filename: str
    ) -> str:
        filename = (
            self.INVALID_CHARS.sub(
                "_",
                filename
            )
            .strip()
        )

        filename = (
            filename.rstrip(
                ". "
            )
        )

        return (
            filename
            or "download"
        )

    def generate(
        self,
        title: str | None = None,
        extension: str = "mp4"
    ) -> str:
        if title:
            base_name = (
                self.sanitize(
                    title
                )
            )
        else:
            base_name = (
                str(
                    uuid4()
                )
            )

        extension = (
            extension
            .lstrip(".")
            .lower()
        )

        return (
            f"{base_name}.{extension}"
        )

    def unique_path(
        self,
        directory: Path,
        filename: str
    ) -> Path:
        path = (
            directory
            / filename
        )

        if not path.exists():
            return path

        stem = path.stem
        suffix = path.suffix

        counter = 1

        while True:
            candidate = (
                directory
                / (
                    f"{stem}_"
                    f"{counter}"
                    f"{suffix}"
                )
            )

            if not candidate.exists():
                return candidate

            counter += 1