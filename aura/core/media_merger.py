import asyncio
from pathlib import Path

from app.logging_config import get_logger


logger = get_logger(__name__)


class MediaMerger:
    async def merge_video_audio(
        self,
        *,
        video_path: Path,
        audio_path: Path,
        output_path: Path
    ) -> bool:
        command = [
            "ffmpeg",
            "-y",
            "-i",
            str(video_path),
            "-i",
            str(audio_path),
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            str(output_path)
        ]

        return await self._run_command(
            command
        )

    async def merge_ts_segments(
        self,
        *,
        segment_files: list[Path],
        output_path: Path
    ) -> bool:
        concat_file = (
            output_path.parent
            / "segments.txt"
        )

        with open(
            concat_file,
            "w",
            encoding="utf-8"
        ) as file:
            for segment in segment_files:
                file.write(
                    f"file '{segment.as_posix()}'\n"
                )

        command = [
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_file),
            "-c",
            "copy",
            str(output_path)
        ]

        success = await self._run_command(
            command
        )

        if concat_file.exists():
            concat_file.unlink()

        return success

    async def convert_format(
        self,
        *,
        input_path: Path,
        output_path: Path
    ) -> bool:
        command = [
            "ffmpeg",
            "-y",
            "-i",
            str(input_path),
            str(output_path)
        ]

        return await self._run_command(
            command
        )

    async def extract_audio(
        self,
        *,
        input_path: Path,
        output_path: Path
    ) -> bool:
        command = [
            "ffmpeg",
            "-y",
            "-i",
            str(input_path),
            "-vn",
            "-acodec",
            "mp3",
            str(output_path)
        ]

        return await self._run_command(
            command
        )

    async def _run_command(
        self,
        command: list[str]
    ) -> bool:
        logger.info(
            "Running FFmpeg command: %s",
            " ".join(command)
        )

        process = await asyncio.create_subprocess_exec(
            *command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )

        _, stderr = await process.communicate()

        if process.returncode != 0:
            logger.error(
                "FFmpeg failed: %s",
                stderr.decode(
                    "utf-8",
                    errors="ignore"
                )
            )

            return False

        return True