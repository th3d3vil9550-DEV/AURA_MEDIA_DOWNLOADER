from enum import Enum


class MediaType(str, Enum):
    MP4 = "mp4"
    WEBM = "webm"
    HLS = "hls"
    DASH = "dash"
    AUDIO = "audio"
    IMAGE = "image"
    UNKNOWN = "unknown"


class SkillStatus(str, Enum):
    SUCCESS = "success"
    FAILED = "failed"
    PARTIAL = "partial"
    SKIPPED = "skipped"


class DownloadStatus(str, Enum):
    PENDING = "pending"
    ANALYZING = "analyzing"
    DOWNLOADING = "downloading"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class ConfidenceLevel(str, Enum):
    VERY_LOW = "very_low"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    VERY_HIGH = "very_high"


SUPPORTED_VIDEO_EXTENSIONS = {
    ".mp4",
    ".webm",
    ".mkv",
    ".avi",
    ".mov",
    ".flv",
    ".wmv",
    ".m4v"
}

SUPPORTED_AUDIO_EXTENSIONS = {
    ".mp3",
    ".aac",
    ".wav",
    ".ogg",
    ".flac",
    ".m4a"
}

HLS_EXTENSIONS = {
    ".m3u8"
}

DASH_EXTENSIONS = {
    ".mpd"
}

VIDEO_CONTENT_TYPES = {
    "video/mp4",
    "video/webm",
    "video/x-msvideo",
    "video/quicktime",
    "application/vnd.apple.mpegurl",
    "application/x-mpegurl",
    "application/dash+xml"
}

COMMON_VIDEO_PATTERNS = [
    ".mp4",
    ".webm",
    ".m3u8",
    ".mpd",
    "/playlist",
    "/manifest",
    "/video",
    "/stream",
    "/media"
]

COMMON_PLAYER_LIBRARIES = {
    "videojs": "Video.js",
    "jwplayer": "JW Player",
    "hls.js": "HLS.js",
    "shaka": "Shaka Player",
    "plyr": "Plyr",
    "clappr": "Clappr",
    "dashjs": "Dash.js"
}

DEFAULT_HEADERS = {
    "Accept": "*/*",
    "Connection": "keep-alive"
}