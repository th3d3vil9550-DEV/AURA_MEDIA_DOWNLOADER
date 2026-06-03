import asyncio
from pathlib import Path

from downloaders.base_downloader import BaseDownloader


class DASHDownloader(BaseDownloader):
    name = "DASHDownloader"

    async def download(
        self,
        *,
        media_url: str,
        output_path: Path
    ) -> dict:
        try:
            output_path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            command = [
                "ffmpeg",
                "-y",
                "-i",
                media_url,
                "-c",
                "copy",
                str(output_path)
            ]

            process = await asyncio.create_subprocess_exec(
                *command,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )

            _, stderr = await process.communicate()

            if process.returncode != 0:
                return self.build_result(
                    success=False,
                    media_url=media_url,
                    output_path=output_path,
                    error=stderr.decode(
                        "utf-8",
                        errors="ignore"
                    )
                )

            return self.build_result(
                success=True,
                media_url=media_url,
                output_path=output_path,
                file_size=(
                    output_path.stat().st_size
                    if output_path.exists()
                    else 0
                )
            )

        except Exception as exc:
            return self.build_result(
                success=False,
                media_url=media_url,
                output_path=output_path,
                error=str(exc)
            )