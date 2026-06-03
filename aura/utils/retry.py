import asyncio
from collections.abc import Callable
from collections.abc import Awaitable


class Retry:
    async def execute(
        self,
        func: Callable[..., Awaitable],
        *args,
        retries: int = 3,
        delay: float = 1.0,
        exceptions: tuple = (Exception,),
        **kwargs
    ):
        last_exception = None

        for attempt in range(
            retries + 1
        ):
            try:
                return await func(
                    *args,
                    **kwargs
                )

            except exceptions as exc:
                last_exception = exc

                if attempt >= retries:
                    break

                await asyncio.sleep(
                    delay
                )

        raise last_exception

    async def execute_with_backoff(
        self,
        func: Callable[..., Awaitable],
        *args,
        retries: int = 5,
        initial_delay: float = 1.0,
        exceptions: tuple = (Exception,),
        **kwargs
    ):
        last_exception = None
        delay = initial_delay

        for attempt in range(
            retries + 1
        ):
            try:
                return await func(
                    *args,
                    **kwargs
                )

            except exceptions as exc:
                last_exception = exc

                if attempt >= retries:
                    break

                await asyncio.sleep(
                    delay
                )

                delay *= 2

        raise last_exception

    async def execute_with_result_check(
        self,
        func: Callable[..., Awaitable],
        validator: Callable,
        *args,
        retries: int = 3,
        delay: float = 1.0,
        **kwargs
    ):
        for attempt in range(
            retries + 1
        ):
            result = await func(
                *args,
                **kwargs
            )

            if validator(
                result
            ):
                return result

            if attempt < retries:
                await asyncio.sleep(
                    delay
                )

        return result