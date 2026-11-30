"""Visual analysis helper: download a YouTube video, extract key frames, build labelled contact sheets.

Usage: python visual.py <video_id_or_url> [--every 2] [--max-height 720]
Output: data/knowledge/visual/<id>/
          video.mp4          (deleted after frames unless --keep)
          frames/<sec>.jpg   (scene-change + periodic frames)
          sheet_XX.jpg       (6 frames per sheet with timestamps, for viewing)
          meta.json
"""
import argparse
import json
import re
import sys
from pathlib import Path

import cv2
import numpy as np
import yt_dlp
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
VDIR = ROOT / "data" / "knowledge" / "visual"
# Netscape-format YouTube cookies exported from the user's browser (gitignored). Used when present,
# so YouTube treats downloads as a signed-in user instead of answering "confirm you're not a bot".
COOKIES_FILE = ROOT / "youtube_cookies.txt"


def _with_cookies(opts: dict) -> dict:
    if COOKIES_FILE.exists() and COOKIES_FILE.stat().st_size > 0:
        opts["cookiefile"] = str(COOKIES_FILE)
    return opts


def video_id(s: str) -> str:
    m = re.search(r"(?:v=|shorts/|youtu\.be/)([\w-]{11})", s)
    return m.group(1) if m else s


def download(vid: str, out: Path, max_h: int) -> dict:
    opts = {
        # video-only stream is enough for frames (no ffmpeg merge needed)
        "format": f"bv*[height<={max_h}][ext=mp4]/bv*[height<={max_h}]/b[height<={max_h}]/bv*/b",
        "outtmpl": str(out / "video.%(ext)s"), "quiet": True, "no_warnings": True,
    }
    with yt_dlp.YoutubeDL(_with_cookies(opts)) as y:
        info = y.extract_info(f"https://www.youtube.com/watch?v={vid}", download=True)
    return {"id": vid, "title": info.get("title"), "channel": info.get("channel"),
            "duration": info.get("duration"), "description": (info.get("description") or "")[:1500]}


def extract(video: Path, fdir: Path, every: float, scene_thresh: float = 0.35) -> list[float]:
    fdir.mkdir(parents=True, exist_ok=True)
    cap = cv2.VideoCapture(str(video))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    step = max(1, int(fps / 2))                 # sample at 2 fps for scene detection
    prev_hist, last_saved, saved, n = None, -1e9, [], 0
    while True:
        ok = cap.grab()
        if not ok:
            break
        if n % step == 0:
            ok, frame = cap.retrieve()
            if not ok:
                break
            t = n / fps
            hsv = cv2.cvtColor(cv2.resize(frame, (160, 90)), cv2.COLOR_BGR2HSV)
            hist = cv2.normalize(cv2.calcHist([hsv], [0, 1], None, [32, 32], [0, 180, 0, 256]), None).flatten()
            scene = prev_hist is not None and cv2.compareHist(prev_hist, hist, cv2.HISTCMP_BHATTACHARYYA) > scene_thresh
            if (scene and t - last_saved >= 0.8) or t - last_saved >= every:
                cv2.imwrite(str(fdir / f"{t:07.1f}.jpg"), frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
                saved.append(round(t, 1))
                last_saved = t
            prev_hist = hist
        n += 1
    cap.release()
    return saved


def sheets(fdir: Path, out: Path, per: int = 6, cols: int = 3, cell_w: int = 420) -> list[str]:
    files = sorted(fdir.glob("*.jpg"))
    paths = []
    for k in range(0, len(files), per):
        imgs = [Image.open(f) for f in files[k:k + per]]
        w, h = imgs[0].size
        cell_h = int(cell_w * h / w)
        rows = (len(imgs) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * cell_w, rows * (cell_h + 22)), "white")
        d = ImageDraw.Draw(sheet)
        for i, (img, f) in enumerate(zip(imgs, files[k:k + per])):
            x, y = (i % cols) * cell_w, (i // cols) * (cell_h + 22)
            sheet.paste(img.resize((cell_w, cell_h)), (x, y + 22))
            t = float(f.stem)
            d.text((x + 6, y + 4), f"[{int(t // 60):02d}:{t % 60:04.1f}]", fill="black")
        p = out / f"sheet_{k // per + 1:02d}.jpg"
        sheet.save(p, quality=85)
        paths.append(str(p))
    return paths


def download_audio(vid: str, out: Path) -> Path:
    opts = {"format": "ba[ext=m4a]/ba/b", "outtmpl": str(out / "audio.%(ext)s"), "quiet": True, "no_warnings": True}
    with yt_dlp.YoutubeDL(_with_cookies(opts)) as y:
        y.download([f"https://www.youtube.com/watch?v={vid}"])
    return next(out.glob("audio.*"))


_WHISPER = {}


def _decode(path: Path, sr: int = 16000) -> np.ndarray:
    """Decode any audio file to 16 kHz mono float32 (PyAV; avoids faster-whisper's PyAV-version issue)."""
    import av
    chunks = []
    with av.open(str(path)) as c:
        rs = av.AudioResampler(format="s16", layout="mono", rate=sr)
        for frame in c.decode(audio=0):
            for f in rs.resample(frame):
                chunks.append(f.to_ndarray().reshape(-1))
        for f in rs.resample(None):
            chunks.append(f.to_ndarray().reshape(-1))
    return (np.concatenate(chunks).astype(np.float32) / 32768.0) if chunks else np.zeros(0, np.float32)


def transcribe(audio: Path, model_size: str = "small", lang: str = "hi") -> list[dict]:
    """Local speech-to-text (CPU, int8). Returns [{start, end, text}]."""
    from faster_whisper import WhisperModel
    if model_size not in _WHISPER:
        _WHISPER[model_size] = WhisperModel(model_size, device="cpu", compute_type="int8")
    segs, _ = _WHISPER[model_size].transcribe(_decode(audio), language=lang, vad_filter=True, beam_size=1)
    return [{"start": round(s.start, 1), "end": round(s.end, 1), "text": s.text.strip()} for s in segs]


def storyboard(out: Path, frames: list[float], speech: list[dict]) -> str:
    """Markdown: each frame timestamp with the words spoken around it (audio + video in sync)."""
    lines = [f"# Storyboard {out.name}", ""]
    for t in frames:
        said = " ".join(s["text"] for s in speech if s["start"] <= t + 1.5 and s["end"] >= t - 1.5)
        lines.append(f"- [{int(t // 60):02d}:{t % 60:04.1f}] frames/{t:07.1f}.jpg — {said}")
    p = out / "storyboard.md"
    p.write_text("\n".join(lines), encoding="utf-8")
    return str(p)


def run(src: str, every: float = 2.0, max_h: int = 720, keep: bool = False, audio: bool = True,
        model_size: str = "small") -> dict:
    vid = video_id(src)
    out = VDIR / vid
    out.mkdir(parents=True, exist_ok=True)
    if (out / "meta.json").exists():
        meta = json.loads((out / "meta.json").read_text(encoding="utf-8"))
    else:
        meta = download(vid, out, max_h)
        video = next(out.glob("video.*"))
        meta["frames"] = extract(video, out / "frames", every)
        meta["sheets"] = sheets(out / "frames", out)
        if not keep:
            video.unlink()
    if audio and not (out / "speech.json").exists():
        a = download_audio(vid, out)
        speech = transcribe(a, model_size)
        (out / "speech.json").write_text(json.dumps(speech, ensure_ascii=False, indent=1), encoding="utf-8")
        if not keep:
            a.unlink()
    if (out / "speech.json").exists():
        speech = json.loads((out / "speech.json").read_text(encoding="utf-8"))
        meta["storyboard"] = storyboard(out, meta["frames"], speech)
    (out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    return meta


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--every", type=float, default=2.0)
    ap.add_argument("--max-height", type=int, default=720)
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--no-audio", action="store_true")
    ap.add_argument("--model", default="small")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    m = run(a.src, a.every, a.max_height, a.keep, not a.no_audio, a.model)
    print(json.dumps({k: m[k] for k in ("id", "title", "channel", "duration")}, ensure_ascii=False),
          f"frames={len(m['frames'])} sheets={len(m['sheets'])}")
