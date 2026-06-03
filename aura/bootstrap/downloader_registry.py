from downloaders.mp4_downloader import (
    MP4Downloader
)
from downloaders.hls_downloader import (
    HLSDownloader
)
from downloaders.dash_downloader import (
    DASHDownloader
)
from downloaders.parallel_downloader import (
    ParallelDownloader
)
from downloaders.segmented_downloader import (
    SegmentedDownloader
)


class DownloaderRegistry:
    def __init__(
        self
    ) -> None:
        self.downloaders = {}

    def initialize(
        self
    ) -> None:
        self.downloaders = {
            "mp4":
                MP4Downloader(),
            "webm":
                MP4Downloader(),
            "mp3":
                MP4Downloader(),
            "m4a":
                MP4Downloader(),
            "hls":
                HLSDownloader(),
            "dash":
                DASHDownloader(),
            "parallel":
                ParallelDownloader(),
            "segment":
                SegmentedDownloader()
        }

    def get(
        self,
        downloader_type: str
    ):
        return self.downloaders.get(
            downloader_type
        )

    def register(
        self,
        downloader_type: str,
        downloader
    ) -> None:
        self.downloaders[
            downloader_type
        ] = downloader

    def supported_types(
        self
    ) -> list[str]:
        return list(
            self.downloaders.keys()
        )

    def count(
        self
    ) -> int:
        return len(
            self.downloaders
        )