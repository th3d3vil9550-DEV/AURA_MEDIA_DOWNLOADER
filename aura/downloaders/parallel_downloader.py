import asyncio
from pathlib import Path

import aiofiles
import aiohttp

from downloaders.base_downloader import BaseDownloader


class ParallelDownloader(BaseDownloader):
    name = "ParallelDownloader"

    def __init__(
        self,
        max_connections: int = 8
    ) -> None:
        self.max_connections = max_connections

    async def download(
        self,
        *,
        media_url: str,
        output_path: Path
    ) -> dict:
        try:
            file_size = await self._get_size(media_url)

            if file_size <= 0:
                return self.build_result(
                    success=False,
                    media_url=media_url,
                    output_path=output_path,
                    error="Unable to determine file size"
                )

            chunk_size = file_size // self.max_connections
            tasks = []
            temp_files = []

            for index in range(self.max_connections):
                start = index * chunk_size
                end = (
                    file_size - 1
                    if index == self.max_connections - 1
                    else ((index + 1) * chunk_size) - 1
                )

                temp_file = (
                    output_path.parent
                    / f"{output_path.name}.part{index}"
                )
                temp_files.append(temp_file)
                tasks.append(
                    self._download_range(
                        media_url, start, end, temp_file
                    )
                )

            await asyncio.gather(*tasks)

            # FIX: use aiofiles for async merge
            async with aiofiles.open(output_path, "wb") as dest:
                for file in temp_files:
                    async with aiofiles.open(file, "rb") as src:
                        await dest.write(await src.read())
                    file.unlink(missing_ok=True)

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

    async def _get_size(self, url: str) -> int:
        async with aiohttp.ClientSession() as session:
            async with session.head(url) as response:
                return int(
                    response.headers.get("Content-Length", 0)
                )

    async def _download_range(
        self,
        url: str,
        start: int,
        end: int,
        output_path: Path
    ) -> None:
        headers = {"Range": f"bytes={start}-{end}"}

        async with aiohttp.ClientSession() as session:
            async with session.get(
                url, headers=headers
            ) as response:
                response.raise_for_status()

                async with aiofiles.open(
                    output_path, "wb"
                ) as file:
                    async for chunk in (
                        response.content.iter_chunked(
                            1024 * 1024
                        )
                    ):
                        await file.write(chunk)
