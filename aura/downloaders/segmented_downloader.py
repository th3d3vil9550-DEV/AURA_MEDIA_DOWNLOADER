import asyncio
from pathlib import Path

import aiofiles
import aiohttp

from downloaders.base_downloader import BaseDownloader


class SegmentedDownloader(BaseDownloader):
    name = "SegmentedDownloader"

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

            timeout = aiohttp.ClientTimeout(
                total=None
            )

            async with aiohttp.ClientSession(
                timeout=timeout
            ) as session:
                async with session.get(
                    media_url
                ) as response:
                    response.raise_for_status()

                    # FIX: use aiofiles
                    async with aiofiles.open(
                        output_path,
                        "wb"
                    ) as file:
                        async for chunk in (
                            response.content.iter_chunked(
                                512 * 1024
                            )
                        ):
                            await file.write(chunk)

            return self.build_result(
                success=True,
                media_url=media_url,
                output_path=output_path,
                file_size=output_path.stat().st_size
            )

        except Exception as exc:
            return self.build_result(
                success=False,
                media_url=media_url,
                output_path=output_path,
                error=str(exc)
            )

    async def download_segments(
        self,
        *,
        segment_urls: list[str],
        output_directory: Path
    ) -> list[Path]:
        output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        tasks = []

        for index, url in enumerate(
            segment_urls
        ):
            segment_path = (
                output_directory
                / f"segment_{index:06d}.bin"
            )

            tasks.append(
                self._download_segment(
                    url=url,
                    output_path=segment_path
                )
            )

        results = await asyncio.gather(
            *tasks,
            return_exceptions=True
        )

        return [
            path
            for path in results
            if isinstance(path, Path)
        ]

    async def _download_segment(
        self,
        *,
        url: str,
        output_path: Path
    ) -> Path | None:
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    response.raise_for_status()

                    async with aiofiles.open(
                        output_path, "wb"
                    ) as file:
                        async for chunk in (
                            response.content.iter_chunked(
                                128 * 1024
                            )
                        ):
                            await file.write(chunk)

            return output_path

        except Exception:
            return None
