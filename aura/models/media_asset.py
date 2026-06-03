from dataclasses import dataclass
from dataclasses import field


@dataclass
class MediaAsset:
    url: str

    source: str

    media_type: str

    confidence: float = 0.0

    title: str | None = None

    mime_type: str | None = None

    file_size: int | None = None

    duration: float | None = None

    width: int | None = None

    height: int | None = None

    thumbnail: str | None = None

    headers: dict = field(
        default_factory=dict
    )

    metadata: dict = field(
        default_factory=dict
    )

    downloadable: bool = True

    verified: bool = False

    def resolution(
        self
    ) -> str:
        if (
            self.width
            and
            self.height
        ):
            return (
                f"{self.width}x"
                f"{self.height}"
            )

        return "unknown"

    def to_dict(
        self
    ) -> dict:
        return {
            "url": self.url,
            "source": self.source,
            "media_type": self.media_type,
            "confidence": self.confidence,
            "title": self.title,
            "mime_type": self.mime_type,
            "file_size": self.file_size,
            "duration": self.duration,
            "width": self.width,
            "height": self.height,
            "thumbnail": self.thumbnail,
            "headers": self.headers,
            "metadata": self.metadata,
            "downloadable": self.downloadable,
            "verified": self.verified
        }