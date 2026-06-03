from pathlib import Path
from urllib.parse import urlparse


class Validators:
    def is_valid_url(
        self,
        url: str
    ) -> bool:
        try:
            parsed = urlparse(
                url
            )

            return bool(
                parsed.scheme
                and
                parsed.netloc
            )

        except Exception:
            return False

    def is_http_url(
        self,
        url: str
    ) -> bool:
        if not self.is_valid_url(
            url
        ):
            return False

        return (
            url.startswith(
                "http://"
            )
            or
            url.startswith(
                "https://"
            )
        )

    def is_valid_file(
        self,
        path: str | Path
    ) -> bool:
        try:
            return Path(
                path
            ).exists()

        except Exception:
            return False

    def is_positive_int(
        self,
        value
    ) -> bool:
        return (
            isinstance(
                value,
                int
            )
            and
            value > 0
        )

    def is_non_empty_string(
        self,
        value
    ) -> bool:
        return (
            isinstance(
                value,
                str
            )
            and
            bool(
                value.strip()
            )
        )

    def validate_download_request(
        self,
        media_url: str,
        output_path: str
    ) -> tuple[
        bool,
        str
    ]:
        if not self.is_http_url(
            media_url
        ):
            return (
                False,
                "Invalid media URL"
            )

        if not self.is_non_empty_string(
            output_path
        ):
            return (
                False,
                "Invalid output path"
            )

        return (
            True,
            ""
        )

    def validate_scan_request(
        self,
        url: str
    ) -> tuple[
        bool,
        str
    ]:
        if not self.is_http_url(
            url
        ):
            return (
                False,
                "Invalid URL"
            )

        return (
            True,
            ""
        )