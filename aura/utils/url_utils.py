from urllib.parse import (
    urljoin,
    urlparse,
    parse_qs
)


class URLUtils:
    def normalize(
        self,
        url: str
    ) -> str:
        parsed = urlparse(
            url.strip()
        )

        return parsed.geturl()

    def domain(
        self,
        url: str
    ) -> str:
        return urlparse(
            url
        ).netloc

    def path(
        self,
        url: str
    ) -> str:
        return urlparse(
            url
        ).path

    def query_params(
        self,
        url: str
    ) -> dict:
        return parse_qs(
            urlparse(
                url
            ).query
        )

    def is_absolute(
        self,
        url: str
    ) -> bool:
        parsed = urlparse(
            url
        )

        return bool(
            parsed.scheme
            and
            parsed.netloc
        )

    def make_absolute(
        self,
        base_url: str,
        target_url: str
    ) -> str:
        return urljoin(
            base_url,
            target_url
        )

    def filename_from_url(
        self,
        url: str
    ) -> str:
        path = self.path(
            url
        )

        if "/" not in path:
            return path

        return (
            path.split("/")[-1]
            or "download"
        )

    def remove_fragment(
        self,
        url: str
    ) -> str:
        parsed = urlparse(
            url
        )

        return parsed._replace(
            fragment=""
        ).geturl()