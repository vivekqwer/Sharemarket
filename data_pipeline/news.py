"""Collect market news from public RSS feeds into SQLite (deduplicated by link)."""
import sqlite3
import time
from datetime import datetime, timezone

import feedparser
import requests

from config import NEWS_DB, HEADERS, get_logger

log = get_logger("news")

FEEDS = {
    # India
    "ET Markets": ("IN", "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms"),
    "ET Stocks": ("IN", "https://economictimes.indiatimes.com/markets/stocks/rssfeeds/2146842.cms"),
    "Moneycontrol Markets": ("IN", "https://www.moneycontrol.com/rss/marketreports.xml"),
    "Moneycontrol Latest": ("IN", "https://www.moneycontrol.com/rss/latestnews.xml"),
    "Moneycontrol Business": ("IN", "https://www.moneycontrol.com/rss/business.xml"),
    "Livemint Markets": ("IN", "https://www.livemint.com/rss/markets"),
    "Business Standard Markets": ("IN", "https://www.business-standard.com/rss/markets-106.rss"),
    "NSE Announcements": ("IN", "https://nsearchives.nseindia.com/content/RSS/Online_announcements.xml"),
    "Google News India": ("IN", "https://news.google.com/rss/search?q=NSE+OR+Sensex+OR+Nifty+stock&hl=en-IN&gl=IN&ceid=IN:en"),
    # US
    "CNBC Top": ("US", "https://www.cnbc.com/id/100003114/device/rss/rss.html"),
    "CNBC Markets": ("US", "https://www.cnbc.com/id/20910258/device/rss/rss.html"),
    "Yahoo Finance": ("US", "https://feeds.finance.yahoo.com/rss/2.0/headline?s=^GSPC,^DJI,^IXIC&region=US&lang=en-US"),
    "Google News US": ("US", "https://news.google.com/rss/search?q=stock+market&hl=en-US&gl=US&ceid=US:en"),
    # Singapore
    "Business Times SG": ("SG", "https://www.businesstimes.com.sg/rss/companies-markets"),
    "Google News SG": ("SG", "https://news.google.com/rss/search?q=SGX+OR+STI+stocks&hl=en-SG&gl=SG&ceid=SG:en"),
}

SCHEMA = """
CREATE TABLE IF NOT EXISTS news (
    link TEXT PRIMARY KEY,
    title TEXT,
    summary TEXT,
    source TEXT,
    region TEXT,
    published TEXT,
    fetched TEXT
);
CREATE INDEX IF NOT EXISTS idx_news_published ON news(published);
"""


def _published(entry) -> str | None:
    t = entry.get("published_parsed") or entry.get("updated_parsed")
    return datetime(*t[:6], tzinfo=timezone.utc).isoformat() if t else None


def collect() -> int:
    con = sqlite3.connect(NEWS_DB)
    con.executescript(SCHEMA)
    now = datetime.now(timezone.utc).isoformat()
    total_new = 0
    for source, (region, url) in FEEDS.items():
        try:
            r = requests.get(url, headers=HEADERS, timeout=30)
            r.raise_for_status()
            feed = feedparser.parse(r.content)
        except Exception as e:
            log.warning("%s failed: %s", source, e)
            continue
        rows = [
            (e.get("link"), e.get("title"), e.get("summary", "")[:2000], source, region, _published(e), now)
            for e in feed.entries if e.get("link")
        ]
        before = con.total_changes
        con.executemany("INSERT OR IGNORE INTO news VALUES (?,?,?,?,?,?,?)", rows)
        con.commit()
        added = con.total_changes - before
        total_new += added
        log.info("%s: %d entries, %d new", source, len(rows), added)
        time.sleep(1)
    count = con.execute("SELECT COUNT(*) FROM news").fetchone()[0]
    con.close()
    log.info("news total in db: %d (new this run: %d)", count, total_new)
    return total_new


if __name__ == "__main__":
    collect()
