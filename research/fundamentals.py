"""Company fundamentals from Yahoo Finance (free, incomplete, not point-in-time).

Used as a soft input and as a veto for clearly weak companies. Missing data lowers confidence; it never
counts as a pass. Cached for 7 days.
"""
import time
from datetime import datetime, timezone

import numpy as np

from .common import FUND, read_json, safe, write_json

TTL_DAYS = 7
KEYS = ["trailingPE", "forwardPE", "priceToBook", "returnOnEquity", "debtToEquity", "profitMargins",
        "revenueGrowth", "earningsGrowth", "marketCap", "dividendYield", "beta", "sector", "industry",
        "heldPercentInsiders", "heldPercentInstitutions", "currentRatio", "freeCashflow", "recommendationKey",
        "targetMeanPrice", "numberOfAnalystOpinions"]


def _fetch(ticker: str) -> dict:
    import yfinance as yf
    t = yf.Ticker(ticker)
    info = {}
    for attempt in range(2):
        try:
            info = t.info or {}
            if info:
                break
        except Exception:
            time.sleep(2)
    out = {k: info.get(k) for k in KEYS}
    earnings = None
    try:
        cal = t.calendar
        ed = cal.get("Earnings Date") if isinstance(cal, dict) else None
        if ed:
            d = ed[0] if isinstance(ed, (list, tuple)) else ed
            earnings = d.isoformat() if hasattr(d, "isoformat") else str(d)
    except Exception:
        pass
    out["earnings_date"] = earnings
    return out


def get(ticker: str, force: bool = False) -> dict:
    f = FUND / f"{safe(ticker)}.json"
    cached = read_json(f)
    if cached and not force:
        try:
            age = (datetime.now(timezone.utc) - datetime.fromisoformat(cached["fetched"])).days
            if age < TTL_DAYS:
                return cached
        except Exception:
            pass
    try:
        raw = _fetch(ticker)
        ok = any(raw.get(k) is not None for k in ("trailingPE", "returnOnEquity", "marketCap"))
    except Exception as e:
        raw, ok = {}, False
        if cached:
            return cached
    res = {"available": ok, "fetched": datetime.now(timezone.utc).isoformat(), "fields": raw}
    res.update(score_fields(raw) if ok else {"score": 0.0, "confidence": 0.0, "notes": ["Fundamentals unavailable"]})
    write_json(f, res)
    return res


def score_fields(f: dict) -> dict:
    """-100..100 from ROE, margins, leverage, growth, valuation. Max +7 points -> 100."""
    pts, present, notes = 0.0, 0, []
    financial = (f.get("sector") or "").lower().startswith("financial")

    def has(k):
        return f.get(k) is not None and not (isinstance(f[k], float) and np.isnan(f[k]))

    if has("returnOnEquity"):
        present += 1
        roe = f["returnOnEquity"]
        pts += 2 if roe >= 0.18 else 1 if roe >= 0.12 else -2 if roe < 0.05 else 0
        notes.append(f"ROE {roe * 100:.0f}%")
    if has("profitMargins"):
        present += 1
        m = f["profitMargins"]
        pts += 1 if m >= 0.15 else -1 if m < 0.03 else 0
        notes.append(f"Net margin {m * 100:.0f}%")
    if has("debtToEquity") and not financial:
        present += 1
        d = f["debtToEquity"]
        pts += 1 if d < 50 else -2 if d > 150 else 0
        notes.append(f"Debt/Equity {d:.0f}")
    if has("revenueGrowth"):
        present += 1
        g = f["revenueGrowth"]
        pts += 1 if g >= 0.12 else -1 if g < 0 else 0
        notes.append(f"Revenue growth {g * 100:.0f}%")
    if has("earningsGrowth"):
        present += 1
        g = f["earningsGrowth"]
        pts += 1 if g >= 0.15 else -1 if g < -0.10 else 0
        notes.append(f"Earnings growth {g * 100:.0f}%")
    if has("trailingPE"):
        present += 1
        pe = f["trailingPE"]
        pts += 1 if 0 < pe <= 25 else -1 if pe > 60 else 0
        notes.append(f"P/E {pe:.0f}")
    elif has("returnOnEquity") and f["returnOnEquity"] < 0:
        pts -= 2
        notes.append("Loss-making")
    return {"score": float(np.clip(100 * pts / 7.0, -100, 100)), "confidence": present / 6.0, "notes": notes}
