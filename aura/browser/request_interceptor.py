from playwright.async_api import Page

from app.logging_config import get_logger


logger = get_logger(__name__)


class RequestInterceptor:
    def __init__(self) -> None:
        self.intercepted_requests = []
        self.blocked_resource_types = {
            "font"
        }

        self.blocked_domains = set()

    async def attach(
        self,
        page: Page
    ) -> None:
        await page.route(
            "**/*",
            self._handle_route
        )

    async def _handle_route(
        self,
        route
    ) -> None:
        request = route.request

        try:
            request_data = {
                "url": request.url,
                "method": request.method,
                "resource_type": request.resource_type
            }

            self.intercepted_requests.append(
                request_data
            )

            if self._should_block(
                request
            ):
                await route.abort()
                return

            await route.continue_()

        except Exception as exc:
            logger.exception(
                "Request interception failed",
                exc_info=exc
            )

            try:
                await route.continue_()
            except Exception:
                pass

    def _should_block(
        self,
        request
    ) -> bool:
        if (
            request.resource_type
            in self.blocked_resource_types
        ):
            return True

        for domain in self.blocked_domains:
            if domain in request.url:
                return True

        return False

    def block_domain(
        self,
        domain: str
    ) -> None:
        self.blocked_domains.add(
            domain.lower()
        )

    def unblock_domain(
        self,
        domain: str
    ) -> None:
        self.blocked_domains.discard(
            domain.lower()
        )

    def get_requests(
        self
    ) -> list[dict]:
        return self.intercepted_requests

    def clear(
        self
    ) -> None:
        self.intercepted_requests.clear()