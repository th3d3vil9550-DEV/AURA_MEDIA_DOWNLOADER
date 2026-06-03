"""
BrowserManager — complete scan runs inside one dedicated thread.

sync_playwright uses greenlets. Greenlet objects are bound to the thread
that created them and CANNOT be passed to other threads. The only safe
pattern is: create playwright, do ALL work, return plain Python data,
destroy playwright — all within the SAME thread.

This manager spawns a fresh thread per scan, runs everything inside it,
and returns plain dicts. No Playwright objects ever leave the thread.
"""

import re
import threading
import time
from collections import defaultdict
from typing import Any

from app.config import settings
from app.logging_config import get_logger

logger = get_logger(__name__)


# ------------------------------------------------------------------ #
# Helpers that run INSIDE the playwright thread                        #
# ------------------------------------------------------------------ #

MEDIA_URL_PATTERNS = [
    ".mp4", ".webm", ".m3u8", ".mpd", ".ts",
    ".m4s", ".aac", ".mp3", ".m4a",
    "/playlist", "/manifest", "/stream",
]

MEDIA_CONTENT_TYPES = [
    "video/", "audio/",
    "application/vnd.apple.mpegurl",
    "application/x-mpegurl",
    "application/dash+xml",
]

MEDIA_REGEX_PATTERNS = [
    r'https?://[^\s"\'<>]+\.mp4[^\s"\'<>]*',
    r'https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*',
    r'https?://[^\s"\'<>]+\.mpd[^\s"\'<>]*',
    r'https?://[^\s"\'<>]+\.webm[^\s"\'<>]*',
    r'https?://[^\s"\'<>]+\.m4a[^\s"\'<>]*',
]

JS_MEDIA_VARIABLES = [
    "videoUrl", "videoURL", "streamUrl", "streamURL",
    "mediaUrl", "mediaURL", "playlistUrl", "playlistURL",
    "manifestUrl", "sources", "source", "playerConfig",
    "__INITIAL_STATE__", "__NEXT_DATA__",
]

VIDEO_TAG_JS = """
() => {
    const results = [];
    document.querySelectorAll('video, source').forEach(el => {
        const src = el.src || el.currentSrc || el.getAttribute('src');
        if (src && src.startsWith('http')) results.push({src, tag: el.tagName});
    });
    return results;
}
"""

JS_VARIABLE_JS = """
(targets) => {
    const results = [];
    targets.forEach(name => {
        try {
            const v = window[name];
            if (v !== undefined && v !== null)
                results.push({ variable: name, value: JSON.stringify(v).slice(0, 8000) });
        } catch(e) {}
    });
    return results;
}
"""

def _is_media_url(url: str) -> bool:
    u = url.lower()
    return any(p in u for p in MEDIA_URL_PATTERNS)

def _is_media_content_type(ct: str) -> bool:
    ct = ct.lower()
    return any(t in ct for t in MEDIA_CONTENT_TYPES)

def _extract_media_from_text(text: str) -> list[str]:
    found = []
    for pattern in MEDIA_REGEX_PATTERNS:
        for m in re.findall(pattern, text, re.IGNORECASE):
            clean = m.replace("\\u002F", "/").replace("\\/", "/")
            found.append(clean)
    return found

def _infer_media_type(url: str) -> str:
    u = url.lower()
    if ".m3u8" in u: return "hls"
    if ".mpd" in u:  return "dash"
    if ".mp4" in u:  return "mp4"
    if ".webm" in u: return "webm"
    if ".m4a" in u or ".aac" in u or ".mp3" in u: return "audio"
    if ".ts" in u or ".m4s" in u: return "segment"
    return "unknown"

def _score(media_type: str) -> float:
    return {"hls": 95, "dash": 95, "mp4": 90, "webm": 88,
            "audio": 85, "segment": 70}.get(media_type, 55)


def _run_full_scan_in_thread(url: str, timeout_ms: int) -> dict:
    """
    Runs entirely inside a dedicated thread.
    Opens the URL, collects network traffic, runs JS skills,
    returns plain Python dicts — no Playwright objects escape.
    """
    from playwright.sync_api import sync_playwright

    network_requests: list[dict] = []
    network_responses: list[dict] = []

    def on_request(req):
        try:
            network_requests.append({
                "url": req.url,
                "resource_type": req.resource_type,
            })
        except Exception:
            pass

    def on_response(resp):
        try:
            ct = ""
            try:
                ct = resp.headers.get("content-type", "")
            except Exception:
                pass
            network_responses.append({
                "url": resp.url,
                "status": resp.status,
                "content_type": ct,
            })
        except Exception:
            pass

    media_assets: list[dict] = []
    seen_urls: set[str] = set()

    def add_asset(url: str, source: str):
        if not url or url in seen_urls:
            return
        if len(url) < 10 or not url.startswith("http"):
            return
        seen_urls.add(url)
        mt = _infer_media_type(url)
        media_assets.append({
            "url": url,
            "source": source,
            "media_type": mt,
            "confidence": _score(mt),
            "downloadable": True,
            "verified": False,
            "title": None,
            "mime_type": None,
            "file_size": None,
            "duration": None,
            "width": None,
            "height": None,
            "thumbnail": None,
        })

    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(
                headless=True,
                args=[
                    "--disable-blink-features=AutomationControlled",
                    "--disable-dev-shm-usage",
                    "--no-sandbox",
                    "--disable-gpu",
                    "--autoplay-policy=no-user-gesture-required",
                ],
            )
            context = browser.new_context(
                user_agent=(
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/131.0.0.0 Safari/537.36"
                ),
                ignore_https_errors=True,
                viewport={"width": 1920, "height": 1080},
            )
            page = context.new_page()
            page.set_default_timeout(timeout_ms)

            # Attach network listeners
            page.on("request", on_request)
            page.on("response", on_response)

            # Navigate
            try:
                page.goto(url, wait_until="networkidle", timeout=timeout_ms)
            except Exception:
                try:
                    page.goto(url, wait_until="domcontentloaded", timeout=timeout_ms)
                    page.wait_for_timeout(3000)
                except Exception:
                    pass

            # Extra wait for lazy-loaded video players
            page.wait_for_timeout(2000)

            # Skill 1: Network interception
            for item in network_requests:
                if _is_media_url(item["url"]):
                    add_asset(item["url"], "network_request")

            for item in network_responses:
                if _is_media_url(item["url"]) or _is_media_content_type(item["content_type"]):
                    add_asset(item["url"], "network_response")

            # Skill 2: <video> and <source> tags
            try:
                video_tags = page.evaluate(VIDEO_TAG_JS)
                for v in (video_tags or []):
                    add_asset(v.get("src", ""), "video_tag")
            except Exception:
                pass

            # Skill 3: JS global variables
            try:
                js_vars = page.evaluate(JS_VARIABLE_JS, JS_MEDIA_VARIABLES)
                for var in (js_vars or []):
                    content = var.get("value", "")
                    for found_url in _extract_media_from_text(content):
                        add_asset(found_url, f"js_var:{var.get('variable','')}")
            except Exception:
                pass

            # Skill 4: Full page source scan
            try:
                html = page.content()
                for found_url in _extract_media_from_text(html):
                    add_asset(found_url, "page_source")
            except Exception:
                pass

            # Skill 5: iframe sources
            try:
                frames = page.frames
                for frame in frames[1:]:  # skip main frame
                    try:
                        frame_html = frame.content()
                        for found_url in _extract_media_from_text(frame_html):
                            add_asset(found_url, "iframe")
                    except Exception:
                        pass
            except Exception:
                pass

            # Skill 6: og:video and meta tags
            try:
                og_video = page.evaluate("""
                    () => {
                        const selectors = [
                            'meta[property="og:video"]',
                            'meta[property="og:video:url"]',
                            'meta[name="twitter:player:stream"]',
                        ];
                        const results = [];
                        selectors.forEach(s => {
                            const el = document.querySelector(s);
                            if (el) results.push(el.getAttribute('content'));
                        });
                        return results;
                    }
                """)
                for v in (og_video or []):
                    if v:
                        add_asset(v, "og_meta")
            except Exception:
                pass

            context.close()
            browser.close()

    except Exception as exc:
        logger.exception("Playwright scan thread error: %s", exc)
        return {"error": str(exc), "media_assets": []}

    logger.info("Scan complete. Media found: %d", len(media_assets))
    return {
        "media_assets": media_assets,
        "network_requests": len(network_requests),
        "network_responses": len(network_responses),
    }


# ------------------------------------------------------------------ #
# Public BrowserManager                                               #
# ------------------------------------------------------------------ #

class BrowserManager:
    """
    Each scan runs in its own thread. Returns plain dicts.
    No Playwright objects ever cross thread boundaries.
    """

    def __init__(self) -> None:
        self._timeout_ms = getattr(settings, "PLAYWRIGHT_TIMEOUT", 30000)

    async def start(self) -> None:
        # Nothing to initialise — each scan creates its own Playwright instance
        logger.info("BrowserManager ready (per-scan thread mode)")

    async def stop(self) -> None:
        logger.info("BrowserManager stopped")

    async def full_scan(self, url: str) -> dict:
        """
        Runs a complete scan in a dedicated thread.
        Returns plain dict with media_assets list.
        """
        import asyncio
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(
            None,
            _run_full_scan_in_thread,
            url,
            self._timeout_ms,
        )
        return result

    # Legacy compat stubs (scan_service calls these)
    async def open_url(self, url: str):
        raise RuntimeError(
            "Use BrowserManager.full_scan(url) instead of open_url()"
        )

    async def close_context(self, context) -> None:
        pass
