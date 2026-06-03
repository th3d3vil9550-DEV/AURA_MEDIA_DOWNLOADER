import mimetypes


class MimeDetector:
    def from_filename(
        self,
        filename: str
    ) -> str:
        mime_type, _ = (
            mimetypes.guess_type(
                filename
            )
        )

        return (
            mime_type
            or
            "application/octet-stream"
        )

    def from_url(
        self,
        url: str
    ) -> str:
        return self.from_filename(
            url
        )

    def media_category(
        self,
        mime_type: str
    ) -> str:
        if mime_type.startswith(
            "video/"
        ):
            return "video"

        if mime_type.startswith(
            "audio/"
        ):
            return "audio"

        if mime_type.startswith(
            "image/"
        ):
            return "image"

        return "unknown"

    def is_video(
        self,
        mime_type: str
    ) -> bool:
        return (
            self.media_category(
                mime_type
            )
            ==
            "video"
        )

    def is_audio(
        self,
        mime_type: str
    ) -> bool:
        return (
            self.media_category(
                mime_type
            )
            ==
            "audio"
        )

    def is_media(
        self,
        mime_type: str
    ) -> bool:
        return (
            self.media_category(
                mime_type
            )
            in {
                "video",
                "audio"
            }
        )