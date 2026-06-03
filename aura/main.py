from runtime.lifecycle_manager import (
    LifecycleManager
)


def main() -> int:
    lifecycle = (
        LifecycleManager()
    )

    startup = lifecycle.start()

    if not startup.get(
        "success"
    ):
        print(
            "AURA Media Downloader "
            "failed to start."
        )

        print(
            startup
        )

        return 1

    print(
        "AURA Media Downloader "
        "started successfully."
    )

    try:
        input(
            "\nPress ENTER to exit..."
        )

    finally:
        lifecycle.stop()

    return 0


if __name__ == "__main__":
    raise SystemExit(
        main()
    )