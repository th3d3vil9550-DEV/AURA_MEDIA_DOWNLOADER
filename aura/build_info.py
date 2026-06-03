from datetime import timezone
from datetime import datetime


APP_NAME = "AURA Media Downloader"

APP_CODE_NAME = "AURA"

VERSION = "1.0.0"

BUILD_NUMBER = "001"

BUILD_DATE = (
    datetime.now(
        timezone.utc
    ).isoformat()
)

RELEASE_CHANNEL = (
    "production"
)

SUPPORTED_PLATFORMS = [
    "Windows",
    "Linux",
    "Android",
    "macOS",
    "iOS"
]

SUPPORTED_ACCELERATION = [
    "CPU",
    "NVIDIA_NVENC",
    "INTEL_QSV",
    "AMD_AMF"
]

SUPPORTED_STREAMS = [
    "MP4",
    "WEBM",
    "MP3",
    "M4A",
    "HLS",
    "DASH"
]

BUILD_METADATA = {
    "app_name":
        APP_NAME,
    "version":
        VERSION,
    "build_number":
        BUILD_NUMBER,
    "build_date":
        BUILD_DATE,
    "release_channel":
        RELEASE_CHANNEL,
    "platforms":
        SUPPORTED_PLATFORMS,
    "acceleration":
        SUPPORTED_ACCELERATION,
    "streams":
        SUPPORTED_STREAMS
}