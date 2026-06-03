import asyncio
import json
from pathlib import Path

from app.logging_config import get_logger


logger = get_logger(__name__)


class MetadataCollector:
    async def collect(
        self,
        file_path: Path
    ) -> dict:
        if not file_path.exists():
            return {}

        command = [
            "ffprobe",
            "-v",
            "quiet",
            "-print_format",
            "json",
            "-show_format",
            "-show_streams",
            str(file_path)
        ]

        process = await asyncio.create_subprocess_exec(
            *command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )

        stdout, stderr = await process.communicate()

        if process.returncode != 0:
            logger.error(
                "FFprobe failed: %s",
                stderr.decode(
                    "utf-8",
                    errors="ignore"
                )
            )
            return {}

        try:
            metadata = json.loads(
                stdout.decode("utf-8")
            )
        except Exception:
            return {}

        return {
            "filename": file_path.name,
            "file_size": file_path.stat().st_size,
            "format": metadata.get(
                "format",
                {}
            ),
            "streams": metadata.get(
                "streams",
                []
            )
        }

    async def get_duration(
        self,
        file_path: Path
    ) -> float:
        metadata = await self.collect(
            file_path
        )

        try:
            return float(
                metadata["format"][
                    "duration"
                ]
            )
        except Exception:
            return 0.0

    async def get_resolution(
        self,
        file_path: Path
    ) -> tuple[int, int]:
        metadata = await self.collect(
            file_path
        )

        streams = metadata.get(
            "streams",
            []
        )

        for stream in streams:
            if stream.get(
                "codec_type"
            ) == "video":
                return (
                    int(
                        stream.get(
                            "width",
                            0
                        )
                    ),
                    int(
                        stream.get(
                            "height",
                            0
                        )
                    )
                )

        return (0, 0)

    async def get_codec(
        self,
        file_path: Path
    ) -> str | None:
        metadata = await self.collect(
            file_path
        )

        streams = metadata.get(
            "streams",
            []
        )

        for stream in streams:
            if stream.get(
                "codec_type"
            ) == "video":
                return stream.get(
                    "codec_name"
                )

        return None

    async def get_bitrate(
        self,
        file_path: Path
    ) -> int:
        metadata = await self.collect(
            file_path
        )

        try:
            return int(
                metadata["format"][
                    "bit_rate"
                ]
            )
        except Exception:
            return 0