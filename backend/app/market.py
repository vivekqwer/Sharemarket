"""Market data API: overview, signals, stock detail, news, admin."""
import json
import re
import sqlite3
import time
from functools import lru_cache

import pandas as pd
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from .auth import current_user, admin_user
from .db import User, WatchItem, get_db
from .settings import DATA

router = APIRouter(prefix="/api", tags=["market"])

DAILY = DATA / "prices" / "daily"
UNIVERSE_DIRS = ["indices", "nse", "sp500", "sti"]
MARKET_OF = {"nse": "NSE", "sp500": "US", "sti": "SGX", "indices": "INDEX"}


# ---------- signals cache (reload when file changes) ----------
_cache = {"mtime": 0.0, "df": None}


def signals_df() -> pd.DataFrame:
    f = DATA / "signals.parquet"
    if not f.exists():
        raise HTTPException(503, "Signals not generated yet. Run data_pipeline/signals.py")
    m = f.stat().st_mtime
    if m != _cache["mtime"]:
        df = pd.read_parquet(f)
        df["reasons"] = df["reasons"].apply(json.loads)
        _cache.update(mtime=m, df=df)
    return _cache["df"]


def _records(df: pd.DataFrame) -> list[dict]:
    return json.loads(df.to_json(orient="records"))


def _safe(t: str) -> str:
    return t.replace("^", "IDX_").replace("=", "_").replace("/", "_")


def _price_file(ticker: str):
    for u in UNIVERSE_DIRS:
        f = DAILY / u / f"{_safe(ticker)}.parquet"
        if f.exists():
            return f
    return None


# ---------- endpoints ----------
@router.get("/overview")
def overview(user: User = Depends(current_user)):
    df = signals_df()
    idx = df[df["universe"] == "indices"]
    out = {"indices": _records(idx[["ticker", "name", "close", "change_pct", "signal", "score", "date"]]),
           "markets": {}, "generated": df["generated"].iloc[0] if len(df) else None}
    for u in ("nse", "sp500", "sti"):
        d = df[df["universe"] == u]
        if d.empty:
            continue
        cols = ["ticker", "symbol", "name", "close", "change_pct", "signal", "score", "strength", "hit_rate"]
        out["markets"][MARKET_OF[u]] = {
            "gainers": _records(d.nlargest(8, "change_pct")[cols]),
            "losers": _records(d.nsmallest(8, "change_pct")[cols]),
            "strong_buy": _records(d[d["signal"] == "BUY"].nlargest(8, "score")[cols]),
            "strong_sell": _records(d[d["signal"] == "SELL"].nsmallest(8, "score")[cols]),
            "breadth": {
                "advancers": int((d["change_pct"] > 0).sum()), "decliners": int((d["change_pct"] < 0).sum()),
                "buy": int((d["signal"] == "BUY").sum()), "sell": int((d["signal"] == "SELL").sum()),
                "hold": int((d["signal"] == "HOLD").sum()), "total": int(len(d)),
            },
        }
    return out


@router.get("/signals")
def signals(market: str = "ALL", signal: str = "ALL", q: str = "", min_score: float = 0,
            sort: str = "score", order: str = "desc", limit: int = Query(100, le=1000), offset: int = 0,
            user: User = Depends(current_user)):
    df = signals_df()
    df = df[df["universe"] != "indices"]
    if market != "ALL":
        df = df[df["market"] == market]
    if signal != "ALL":
        df = df[df["signal"] == signal]
    if min_score:
        df = df[df["score"].abs() >= min_score]
    if q:
        ql = q.lower()
        df = df[df["symbol"].str.lower().str.contains(ql, regex=False) | df["name"].str.lower().str.contains(ql, regex=False)]
    if sort in df.columns:
        key = df[sort].abs() if sort == "score" and signal == "ALL" else df[sort]
        df = df.loc[key.sort_values(ascending=(order == "asc"), na_position="last").index]
    total = len(df)
    cols = ["ticker", "symbol", "name", "market", "industry", "close", "change_pct", "score", "signal",
            "strength", "entry", "stop_loss", "target", "hit_rate", "hit_samples", "rsi", "vol_ratio", "date"]
    return {"total": total, "rows": _records(df.iloc[offset:offset + limit][cols])}


@router.get("/stock/{ticker}")
def stock(ticker: str, days: int = Query(365, le=10000), user: User = Depends(current_user)):
    df = signals_df()
    row = df[df["ticker"] == ticker]
    f = _price_file(ticker)
    if f is None:
        raise HTTPException(404, "Ticker not found")
    p = pd.read_parquet(f).dropna(subset=["close"])
    c = p["close"]
    p["sma50"], p["sma200"] = c.rolling(50).mean(), c.rolling(200).mean()
    d = c.diff()
    g = d.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean()
    l_ = (-d.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
    p["rsi"] = 100 - 100 / (1 + g / l_)
    p = p.tail(days)
    candles = [{"time": i.strftime("%Y-%m-%d"), "open": round(r.open, 2), "high": round(r.high, 2),
                "low": round(r.low, 2), "close": round(r.close, 2), "volume": float(r.volume or 0),
                "sma50": None if pd.isna(r.sma50) else round(r.sma50, 2),
                "sma200": None if pd.isna(r.sma200) else round(r.sma200, 2),
                "rsi": None if pd.isna(r.rsi) else round(r.rsi, 2)} for i, r in p.iterrows()]
    info = _records(row)[0] if len(row) else {"ticker": ticker}
    return {"info": info, "candles": candles, "news": _news_for(info)}


def _news_for(info: dict, limit: int = 15) -> list[dict]:
    terms = [t for t in {info.get("symbol"), (info.get("name") or "").split(" Limited")[0].split(" Ltd")[0]} if t and len(t) > 2]
    if not terms:
        return []
    return query_news(q="|".join(terms), limit=limit)["rows"]


@router.get("/news")
def news(region: str = "ALL", q: str = "", limit: int = Query(50, le=500), offset: int = 0,
         user: User = Depends(current_user)):
    return query_news(region, q, limit, offset)


def query_news(region: str = "ALL", q: str = "", limit: int = 50, offset: int = 0) -> dict:
    f = DATA / "news.db"
    if not f.exists():
        return {"total": 0, "rows": []}
    con = sqlite3.connect(f)
    con.row_factory = sqlite3.Row
    where, args = [], []
    if region != "ALL":
        where.append("region = ?")
        args.append(region)
    if q:
        parts = [x.strip() for x in q.split("|") if x.strip()]
        where.append("(" + " OR ".join("title LIKE ?" for _ in parts) + ")")
        args += [f"%{x}%" for x in parts]
    w = ("WHERE " + " AND ".join(where)) if where else ""
    total = con.execute(f"SELECT COUNT(*) FROM news {w}", args).fetchone()[0]
    rows = con.execute(f"SELECT title, link, source, region, published, summary FROM news {w} "
                       f"ORDER BY published DESC LIMIT ? OFFSET ?", args + [limit, offset]).fetchall()
    con.close()
    tag = re.compile(r"<[^>]+>")
    return {"total": total, "rows": [{**dict(r), "summary": tag.sub("", r["summary"] or "")[:300]} for r in rows]}


@router.get("/watchlist")
def get_watchlist(user: User = Depends(current_user), db: Session = Depends(get_db)):
    tickers = [w.ticker for w in db.query(WatchItem).filter(WatchItem.user_id == user.id)]
    df = signals_df()
    return _records(df[df["ticker"].isin(tickers)][["ticker", "symbol", "name", "close", "change_pct", "signal", "score", "hit_rate"]])


@router.post("/watchlist/{ticker}")
def add_watch(ticker: str, user: User = Depends(current_user), db: Session = Depends(get_db)):
    if not db.query(WatchItem).filter_by(user_id=user.id, ticker=ticker).first():
        db.add(WatchItem(user_id=user.id, ticker=ticker))
        db.commit()
    return {"ok": True}


@router.delete("/watchlist/{ticker}")
def del_watch(ticker: str, user: User = Depends(current_user), db: Session = Depends(get_db)):
    db.query(WatchItem).filter_by(user_id=user.id, ticker=ticker).delete()
    db.commit()
    return {"ok": True}


@router.get("/admin/users")
def admin_users(_: User = Depends(admin_user), db: Session = Depends(get_db)):
    return [{"id": u.id, "name": u.name, "email": u.email, "role": u.role, "plan": u.plan,
             "active": u.is_active, "created": u.created_at.isoformat()} for u in db.query(User).order_by(User.id)]


@router.post("/admin/users/{uid}")
def admin_update(uid: int, plan: str | None = None, active: bool | None = None, role: str | None = None,
                 _: User = Depends(admin_user), db: Session = Depends(get_db)):
    u = db.get(User, uid)
    if not u:
        raise HTTPException(404)
    if plan in ("free", "pro"):
        u.plan = plan
    if active is not None:
        u.is_active = active
    if role in ("user", "admin"):
        u.role = role
    db.commit()
    return {"ok": True}


@router.get("/status")
def status(user: User = Depends(current_user)):
    yt = DATA / "youtube"
    channels = {}
    if yt.exists():
        for c in yt.iterdir():
            if c.is_dir():
                vids = json.loads((c / "videos.json").read_text(encoding="utf-8")) if (c / "videos.json").exists() else []
                tdir = c / "transcripts"
                channels[c.name] = {"videos": len(vids), "transcripts": len(list(tdir.glob("*.json"))) if tdir.exists() else 0}
    files = {u: len(list((DAILY / u).glob("*.parquet"))) if (DAILY / u).exists() else 0 for u in UNIVERSE_DIRS}
    news_count = 0
    if (DATA / "news.db").exists():
        con = sqlite3.connect(DATA / "news.db")
        news_count = con.execute("SELECT COUNT(*) FROM news").fetchone()[0]
        con.close()
    sig = DATA / "signals.parquet"
    return {"price_files": files, "news": news_count, "youtube": channels,
            "signals_updated": time.strftime("%Y-%m-%d %H:%M", time.localtime(sig.stat().st_mtime)) if sig.exists() else None}
