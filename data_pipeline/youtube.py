"""List every video on the configured YouTube channels and fetch their transcripts.

Output: data/youtube/<channel>/videos.json and data/youtube/<channel>/transcripts/<id>.json
Resumable: already-fetched transcripts are skipped. Videos without captions are recorded.
"""
import json
import random
import sys
import time

import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    NoTranscriptFound, TranscriptsDisabled, VideoUnavailable,
)

from config import YOUTUBE_DIR, YOUTUBE_CHANNELS, get_logger

log = get_logger("youtube")
LANGS = ["hi", "en", "en-IN", "hi-IN"]
TABS = ["videos", "streams", "shorts"]


def list_videos(channel_url: str) -> list[dict]:
    opts = {"extract_flat": True, "quiet": True, "skip_download": True, "ignoreerrors": True}
    videos = {}
    with yt_dlp.YoutubeDL(opts) as ydl:
        for tab in TABS:
            try:
                info = ydl.extract_info(f"{channel_url}/{tab}", download=False)
            except Exception as e:
                log.warning("%s/%s: %s", channel_url, tab, e)
                continue
            for e in (info or {}).get("entries") or []:
                if e and e.get("id"):
                    videos[e["id"]] = {
                        "id": e["id"], "title": e.get("title"), "tab": tab,
                        "duration": e.get("duration"), "views": e.get("view_count"),
                        "url": f"https://www.youtube.com/watch?v={e['id']}",
                    }
    return list(videos.values())


def fetch_transcripts(channel_dir, videos: list[dict]) -> dict:
    tdir = channel_dir / "transcripts"
    tdir.mkdir(exist_ok=True)
    missing_file = channel_dir / "no_transcript.json"
    missing = json.loads(missing_file.read_text()) if missing_file.exists() else {}
    api = YouTubeTranscriptApi()
    stats = {"fetched": 0, "skipped": 0, "none": 0, "error": 0}
    consecutive_errors = 0

    for i, v in enumerate(videos):
        vid = v["id"]
        out = tdir / f"{vid}.json"
        if out.exists() or vid in missing:
            stats["skipped"] += 1
            continue
        try:
            tlist = api.list(vid)
            try:
                tr = tlist.find_transcript(LANGS)
            except NoTranscriptFound:
                tr = next(iter(tlist))
            fetched = tr.fetch()
            out.write_text(json.dumps({
                "id": vid, "title": v.get("title"), "language": tr.language_code,
                "generated": tr.is_generated, "segments": fetched.to_raw_data(),
            }, ensure_ascii=False), encoding="utf-8")
            stats["fetched"] += 1
            consecutive_errors = 0
        except (TranscriptsDisabled, NoTranscriptFound, VideoUnavailable, StopIteration) as e:
            missing[vid] = type(e).__name__
            stats["none"] += 1
        except Exception as e:
            stats["error"] += 1
            consecutive_errors += 1
            log.warning("%s: %s", vid, str(e)[:200])
            if consecutive_errors >= 5:
                log.error("5 consecutive errors (likely IP rate-limit). Stopping; rerun later to resume.")
                break
            time.sleep(30)
        if i % 25 == 0:
            missing_file.write_text(json.dumps(missing))
            log.info("%s: %d/%d %s", channel_dir.name, i + 1, len(videos), stats)
        time.sleep(random.uniform(1.5, 3.5))

    missing_file.write_text(json.dumps(missing))
    return stats


def run(list_only: bool = False):
    for url in YOUTUBE_CHANNELS:
        name = url.rstrip("/").split("@")[-1]
        cdir = YOUTUBE_DIR / name
        cdir.mkdir(exist_ok=True)
        videos = list_videos(url)
        (cdir / "videos.json").write_text(json.dumps(videos, ensure_ascii=False, indent=1), encoding="utf-8")
        log.info("%s: %d videos listed", name, len(videos))
        if not list_only:
            stats = fetch_transcripts(cdir, videos)
            log.info("%s transcripts: %s", name, stats)


if __name__ == "__main__":
    run(list_only="--list-only" in sys.argv)
