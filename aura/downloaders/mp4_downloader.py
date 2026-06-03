import aiofiles
from pathlib import Path

import aiohttp

from downloaders.base_downloader import BaseDownloader


class MP4Downloader(BaseDownloader):
    name = "MP4Downloader"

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

                    # FIX: use aiofiles to avoid blocking event loop
                    async with aiofiles.open(
                        output_path,
                        "wb"
                    ) as file:
                        async for chunk in (
                            response.content.iter_chunked(
                                1024 * 1024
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
