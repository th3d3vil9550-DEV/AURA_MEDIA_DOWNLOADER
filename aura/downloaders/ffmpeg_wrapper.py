import asyncio
from pathlib import Path


class FFmpegWrapper:
    async def run(
        self,
        command: list[str]
    ) -> tuple[bool, str]:
        try:
            process = await asyncio.create_subprocess_exec(
                *command,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )

            stdout, stderr = (
                await process.communicate()
            )

            output = (
                stdout.decode(
                    "utf-8",
                    errors="ignore"
                )
                +
                stderr.decode(
                    "utf-8",
                    errors="ignore"
                )
            )

            return (
                process.returncode == 0,
                output
            )

        except Exception as exc:
            return (
                False,
                str(exc)
            )

    async def download_hls(
        self,
        manifest_url: str,
        output_path: Path
    ) -> tuple[bool, str]:
        command = [
            "ffmpeg",
            "-y",
            "-i",
            manifest_url,
            "-c",
            "copy",
            str(output_path)
        ]

        return await self.run(
            command
        )

    async def download_dash(
        self,
        manifest_url: str,
        output_path: Path
    ) -> tuple[bool, str]:
        command = [
            "ffmpeg",
            "-y",
            "-i",
            manifest_url,
            "-c",
            "copy",
            str(output_path)
        ]

        return await self.run(
            command
        )

    async def merge(
        self,
        video_path: Path,
        audio_path: Path,
        output_path: Path
    ) -> tuple[bool, str]:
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
            "copy",
            str(output_path)
        ]

        return await self.run(
            command
        )

    async def probe(
        self,
        media_path: Path
    ) -> tuple[bool, str]:
        command = [
            "ffprobe",
            str(media_path)
        ]

        return await self.run(
            command
        )