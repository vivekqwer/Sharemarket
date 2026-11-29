"""Shared paths and settings for the data pipeline."""
from pathlib import Path
import logging

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SYMBOLS_DIR = DATA / "symbols"
DAILY_DIR = DATA / "prices" / "daily"
INTRADAY_DIR = DATA / "prices" / "intraday"
NEWS_DB = DATA / "news.db"
YOUTUBE_DIR = DATA / "youtube"
LOG_DIR = ROOT / "logs"

for d in (SYMBOLS_DIR, DAILY_DIR, INTRADAY_DIR, YOUTUBE_DIR, LOG_DIR):
    d.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36",
    "Accept": "*/*",
}

YOUTUBE_CHANNELS = [
    "https://www.youtube.com/@boomingbulls",
    "https://www.youtube.com/@learner_gautammm",
    "https://www.youtube.com/@thetraderoomsss",
    "https://www.youtube.com/@gautammjhaa",
]


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        fmt = logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
        fh = logging.FileHandler(LOG_DIR / f"{name}.log", encoding="utf-8")
        fh.setFormatter(fmt)
        sh = logging.StreamHandler()
        sh.setFormatter(fmt)
        logger.addHandler(fh)
        logger.addHandler(sh)
    return logger
