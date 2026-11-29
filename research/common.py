"""Shared paths, market config and data access for the research engine.

Data access goes through `load_daily` (local parquet, Yahoo-sourced today). When a broker API
(Zerodha Kite / Angel One) is added, implement the same `load_daily` contract there and the
rest of the engine does not change (see ROADMAP.md, "Broker integration").
"""
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DAILY = DATA / "prices" / "daily"
SYMBOLS = DATA / "symbols"
RESEARCH = DATA / "research"
FUND = DATA / "fundamentals"
for _d in (RESEARCH, FUND):
    _d.mkdir(parents=True, exist_ok=True)

UNIVERSE_DIRS = ["nse", "sp500", "sti", "indices"]

MARKETS = {
    # min_value: minimum 20-day average traded value (local currency) to be considered liquid
    "NSE": dict(bench="^NSEI", vix="^INDIAVIX", vix_hi=17.0, min_value=5e7, currency="INR",
                gnews=("en-IN", "IN", "IN:en"), region="IN"),
    "US": dict(bench="^GSPC", vix="^VIX", vix_hi=20.0, min_value=5e6, currency="USD",
               gnews=("en-US", "US", "US:en"), region="US"),
    "SGX": dict(bench="^STI", vix="^VIX", vix_hi=20.0, min_value=1e6, currency="SGD",
                gnews=("en-SG", "SG", "SG:en"), region="SG"),
}


def market_of(ticker: str) -> str:
    if ticker.endswith(".NS"):
        return "NSE"
    if ticker.endswith(".SI"):
        return "SGX"
    if ticker.startswith("^") or ticker.endswith("=X") or ticker.endswith("=F"):
        return "INDEX"
    return "US"


def safe(t: str) -> str:
    return t.replace("^", "IDX_").replace("=", "_").replace("/", "_")


def load_daily(ticker: str) -> pd.DataFrame | None:
    for u in UNIVERSE_DIRS:
        f = DAILY / u / f"{safe(ticker)}.parquet"
        if f.exists():
            df = pd.read_parquet(f).dropna(subset=["close"])
            df = df[(df["high"] >= df["low"]) & (df["close"] > 0)]
            if df.index.tz is not None:
                df.index = df.index.tz_localize(None)
            return df
    return None


_META: dict | None = None


def _load_meta() -> dict:
    global _META
    if _META is not None:
        return _META
    out: dict = {}
    for key in ("nse", "sp500", "sti", "indices", "nifty500"):
        f = SYMBOLS / f"{key}.csv"
        if not f.exists():
            continue
        for r in pd.read_csv(f).to_dict("records"):
            y = r.get("yahoo")
            if not isinstance(y, str):
                continue
            cur = out.setdefault(y, {})
            cur.update({k: v for k, v in r.items() if isinstance(v, str) or (v is not None and v == v)})
    _META = out
    return out


def meta(ticker: str) -> dict:
    m = _load_meta().get(ticker, {})
    return {"ticker": ticker, "symbol": m.get("symbol", ticker.split(".")[0]), "name": m.get("name", ticker),
            "industry": m.get("industry"), "market": market_of(ticker)}


def universe(key: str) -> list[str]:
    f = SYMBOLS / f"{key}.csv"
    return pd.read_csv(f)["yahoo"].dropna().tolist() if f.exists() else []


def clean_json(o):
    """Make numpy/pandas values JSON-safe (NaN -> None)."""
    if isinstance(o, dict):
        return {k: clean_json(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean_json(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return None if (o != o or o in (float("inf"), float("-inf"))) else round(float(o), 4)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, (pd.Timestamp,)):
        return o.strftime("%Y-%m-%d")
    return o


def write_json(path: Path, obj) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(clean_json(obj), ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)


def read_json(path: Path, default=None):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


_GENERIC = {"limited", "ltd", "ltd.", "inc", "inc.", "corporation", "corp", "corp.", "co", "co.", "company",
            "plc", "the", "holdings", "group", "(india)", "india", "of", "and", "&"}


def clean_company_name(name: str) -> str:
    words = [w for w in re.split(r"\s+", name.strip()) if w.lower().strip(",") not in _GENERIC]
    return " ".join(words).strip(", ") or name
