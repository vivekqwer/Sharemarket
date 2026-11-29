"""Per-stock news for the last 90 days: fetch, de-duplicate, score, flag red events.

Sources (public): Google News RSS search (2 queries per stock) and Yahoo Finance per-ticker news.
Sentiment is a transparent finance-headline lexicon (no model download); upgrade path: FinBERT (ROADMAP).
Known limits: headline-only (no article body), negation is not handled, entity matching is name/ticker based.
"""
import hashlib
import math
import re
import sqlite3
import time
from datetime import datetime, timedelta, timezone
from urllib.parse import quote_plus

import feedparser
import requests

from .common import DATA, MARKETS, clean_company_name

DB = DATA / "stock_news.db"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"}
REFRESH_HOURS = 6

POS = {
    "surge": 1.0, "surges": 1.0, "soar": 1.0, "soars": 1.0, "jumps": 0.8, "jump": 0.8, "rallies": 0.8, "rally": 0.8,
    "gains": 0.6, "rises": 0.6, "climbs": 0.6, "hits record": 1.0, "record high": 1.0, "all-time high": 0.8,
    "record profit": 1.2, "profit rises": 1.0, "profit jumps": 1.2, "profit up": 0.8, "net profit up": 0.8,
    "beats estimates": 1.2, "beats": 0.8, "tops estimates": 1.2, "strong results": 1.0, "strong growth": 0.9,
    "revenue growth": 0.6, "margin expansion": 0.8, "upgrade": 1.0, "upgrades": 1.0, "outperform": 0.9,
    "overweight": 0.8, "buy rating": 1.0, "target raised": 1.0, "raises target": 1.0, "price target raised": 1.0,
    "bags order": 1.0, "wins order": 1.0, "order win": 1.0, "secures order": 1.0, "wins contract": 1.0,
    "new order": 0.6, "dividend": 0.5, "bonus issue": 0.6, "buyback": 0.8, "share buyback": 0.8,
    "approval": 0.5, "approved": 0.4, "expansion": 0.5, "turnaround": 0.9, "debt reduction": 0.7,
    "debt-free": 0.8, "stake increase": 0.5, "positive": 0.4, "bullish": 0.7, "momentum": 0.3,
}
NEG = {
    "plunge": -1.2, "plunges": -1.2, "tumbles": -1.0, "slumps": -1.0, "crash": -1.2, "crashes": -1.2, "sinks": -0.9,
    "falls": -0.6, "drops": -0.6, "declines": -0.5, "slides": -0.7, "hits 52-week low": -1.0, "record low": -1.0,
    "profit falls": -1.0, "profit drops": -1.0, "profit down": -0.8, "net loss": -1.0, "loss widens": -1.2,
    "misses estimates": -1.2, "misses": -0.8, "weak results": -1.0, "weak growth": -0.8, "margin pressure": -0.8,
    "downgrade": -1.0, "downgrades": -1.0, "underperform": -0.9, "underweight": -0.8, "sell rating": -1.0,
    "target cut": -1.0, "cuts target": -1.0, "lowers target": -1.0, "price target cut": -1.0,
    "probe": -1.2, "investigation": -1.2, "fraud": -2.0, "scam": -2.0, "raid": -1.5, "raids": -1.5,
    "penalty": -1.0, "fined": -1.0, "sebi order": -1.5, "show cause": -1.2, "default": -1.8, "defaults": -1.8,
    "insolvency": -2.0, "bankruptcy": -2.0, "nclt": -1.5, "delisting": -1.5, "resigns": -0.8, "resignation": -0.8,
    "auditor resigns": -1.8, "lawsuit": -0.8, "class action": -1.0, "recall": -1.0, "ban": -0.9, "banned": -0.9,
    "pledge": -0.6, "stake sale": -0.5, "promoter sells": -0.8, "block deal": -0.2, "layoffs": -0.8, "job cuts": -0.8,
    "warning": -0.6, "cautious": -0.4, "bearish": -0.7, "concern": -0.4, "concerns": -0.4,
}
RED_FLAG = re.compile(
    r"\b(fraud|scam|raid|raids|insolvency|bankruptcy|nclt|default|defaults|delisting|auditor resigns|"
    r"accounting irregularit\w+|going concern|forensic audit|sebi (order|ban|notice|probe)|"
    r"sec (probe|investigation)|ed (raid|probe)|cbi|class action|money laundering|ponzi|"
    r"(cfo|ceo|auditor) (resign\w*|quits|steps down))\b", re.I)
EVENTS = {
    "results": re.compile(r"\b(q[1-4]\b|results?|earnings|quarterly|profit|revenue)\b", re.I),
    "analyst": re.compile(r"\b(upgrade|downgrade|target|brokerage|rating|initiates coverage)\b", re.I),
    "order/deal": re.compile(r"\b(order|contract|deal|acquisition|acquires|merger|stake)\b", re.I),
    "payout": re.compile(r"\b(dividend|bonus|buyback|split)\b", re.I),
    "regulatory": re.compile(r"\b(sebi|sec|rbi|nclt|probe|penalty|fined|notice|ban)\b", re.I),
}


def _db() -> sqlite3.Connection:
    con = sqlite3.connect(DB, timeout=30)
    con.executescript("""
        CREATE TABLE IF NOT EXISTS stock_news (
            ticker TEXT, key TEXT, title TEXT, link TEXT, source TEXT, published TEXT,
            sentiment REAL, red_flag INTEGER, tags TEXT, fetched TEXT,
            PRIMARY KEY (ticker, key));
        CREATE TABLE IF NOT EXISTS fetch_log (ticker TEXT PRIMARY KEY, ts TEXT, n INTEGER, ok INTEGER);
        CREATE INDEX IF NOT EXISTS idx_sn_pub ON stock_news(ticker, published);""")
    return con


def score_title(title: str) -> float:
    t = " " + re.sub(r"\s+", " ", title.lower()) + " "
    s = 0.0
    for lex in (POS, NEG):
        for phrase, w in lex.items():
            if re.search(r"(?<![a-z])" + re.escape(phrase) + r"(?![a-z])", t):
                s += w
    return math.tanh(s / 2.0)


def _norm(title: str) -> str:
    t = re.sub(r"\s+-\s+[^-]{2,40}$", "", title.lower())
    return re.sub(r"[^a-z0-9 ]", "", t).strip()


def _plain(s: str) -> str:
    return re.sub(r"[.\-,'’]", "", s.lower())      # "K.P.R. Mill" -> "kpr mill"


def _matches(title: str, name: str, symbol: str) -> bool:
    orig = clean_company_name(name).split()
    words = _plain(" ".join(orig)).split()
    tl = _plain(title)
    if len(words) >= 2 and " ".join(words[:2]) in tl:
        return True
    if len(words) == 1 and len(words[0]) >= 4 and re.search(r"\b" + re.escape(words[0]) + r"\b", tl):
        return True
    if len(orig) == 1 and len(orig[0]) >= 3 and orig[0].isupper() and re.search(r"\b" + re.escape(orig[0]) + r"\b", title):
        return True   # acronym names (DBS, UOB, TCS): case-sensitive match avoids common words
    return len(symbol) >= 3 and re.search(r"\b" + re.escape(symbol) + r"\b", title) is not None


def _google(name: str, market: str, days: int) -> list[dict]:
    hl, gl, ceid = MARKETS[market]["gnews"]
    base = clean_company_name(name)
    out = []
    for q in (f'"{base}" share', f'"{base}" results OR order OR target OR brokerage OR probe'):
        url = f"https://news.google.com/rss/search?q={quote_plus(q + f' when:{days}d')}&hl={hl}&gl={gl}&ceid={ceid}"
        try:
            r = requests.get(url, headers=HEADERS, timeout=20)
            if r.status_code != 200:
                continue
            feed = feedparser.parse(r.content)
        except Exception:
            continue
        for e in feed.entries:
            pub = e.get("published_parsed")
            out.append({"title": e.get("title", ""), "link": e.get("link", ""),
                        "source": (e.get("source") or {}).get("title") if isinstance(e.get("source"), dict) else None,
                        "published": datetime(*pub[:6], tzinfo=timezone.utc).isoformat() if pub else None})
        time.sleep(0.4)
    return out


def _yahoo(ticker: str) -> list[dict]:
    try:
        import yfinance as yf
        items = yf.Ticker(ticker).news or []
    except Exception:
        return []
    out = []
    for it in items:
        c = it.get("content") or it
        title = c.get("title")
        if not title:
            continue
        link = ((c.get("canonicalUrl") or {}).get("url")) or c.get("link") or ""
        pub = c.get("pubDate") or c.get("providerPublishTime")
        if isinstance(pub, (int, float)):
            pub = datetime.fromtimestamp(pub, tz=timezone.utc).isoformat()
        out.append({"title": title, "link": link, "source": ((c.get("provider") or {}).get("displayName")) or "Yahoo Finance",
                    "published": pub})
    return out


def refresh(ticker: str, name: str, symbol: str, market: str, days: int = 90, force: bool = False) -> dict:
    con = _db()
    try:
        row = con.execute("SELECT ts, n FROM fetch_log WHERE ticker=?", (ticker,)).fetchone()
        if row and not force and datetime.fromisoformat(row[0]) > datetime.now(timezone.utc) - timedelta(hours=REFRESH_HOURS):
            return {"cached": True, "n": row[1]}
        raw = _google(name, market, days) + _yahoo(ticker)
        cutoff = datetime.now(timezone.utc) - timedelta(days=days)
        now = datetime.now(timezone.utc).isoformat()
        rows, seen = [], set()
        for it in raw:
            title = (it["title"] or "").strip()
            if not title or not _matches(title, name, symbol):
                continue
            pub = it["published"]
            try:
                pdt = datetime.fromisoformat(str(pub).replace("Z", "+00:00")) if pub else None
            except ValueError:
                pdt = None
            if pdt is not None:
                if pdt.tzinfo is None:
                    pdt = pdt.replace(tzinfo=timezone.utc)
                if pdt < cutoff:
                    continue
            key = hashlib.md5(_norm(title).encode()).hexdigest()
            if key in seen:
                continue
            seen.add(key)
            tags = [k for k, rx in EVENTS.items() if rx.search(title)]
            rows.append((ticker, key, title, it["link"], it["source"], pdt.isoformat() if pdt else None,
                         score_title(title), 1 if RED_FLAG.search(title) else 0, ",".join(tags), now))
        con.executemany("INSERT OR REPLACE INTO stock_news VALUES (?,?,?,?,?,?,?,?,?,?)", rows)
        con.execute("INSERT OR REPLACE INTO fetch_log VALUES (?,?,?,?)", (ticker, now, len(rows), 1 if raw else 0))
        con.commit()
        return {"cached": False, "n": len(rows), "raw": len(raw)}
    finally:
        con.close()


def summary(ticker: str, days: int = 90, limit: int = 40) -> dict:
    con = _db()
    try:
        cutoff = (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()
        rows = con.execute("SELECT title, link, source, published, sentiment, red_flag, tags FROM stock_news "
                           "WHERE ticker=? AND (published IS NULL OR published>=?) ORDER BY published DESC",
                           (ticker, cutoff)).fetchall()
        log = con.execute("SELECT ts, ok FROM fetch_log WHERE ticker=?", (ticker,)).fetchone()
    finally:
        con.close()
    now = datetime.now(timezone.utc)
    items, wsum, ssum, recent, older, flags = [], 0.0, 0.0, [], [], []
    for title, link, source, pub, sent, red, tags in rows:
        try:
            age = (now - datetime.fromisoformat(pub)).total_seconds() / 86400 if pub else 45.0
        except ValueError:
            age = 45.0
        w = math.exp(-age / 30.0)
        wsum += w
        ssum += w * sent
        (recent if age <= 14 else older).append(sent)
        if red and age <= 30:
            flags.append({"title": title, "link": link, "age_days": round(age, 1)})
        items.append({"title": title, "link": link, "source": source, "published": pub,
                      "sentiment": round(sent, 2), "red_flag": bool(red), "tags": [t for t in (tags or "").split(",") if t]})
    n = len(rows)
    score = ssum / wsum if wsum else 0.0
    trend = (sum(recent) / len(recent) - sum(older) / len(older)) if recent and older else None
    return {"available": log is not None and n > 0, "fetched": log[0] if log else None, "n": n,
            "n_14d": len(recent), "score": round(score, 3), "trend": None if trend is None else round(trend, 3),
            "confidence": min(1.0, n / 15.0), "red_flags": flags,
            "positive": sum(1 for i in items if i["sentiment"] > 0.2),
            "negative": sum(1 for i in items if i["sentiment"] < -0.2), "items": items[:limit]}
