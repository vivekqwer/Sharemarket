"""Research engine: gathers every evidence module for one stock and issues a gated, explained verdict.

Verdicts: BUY (all gates pass) | WATCH (leaning positive, not enough) | HOLD (no edge) | EXIT (clear downtrend,
for existing holders) | AVOID (hard blocker: illiquid, stale data, red-flag news, earnings imminent, too volatile).
Conviction is a 0-100 evidence-agreement score, NOT a probability of profit. The honest accuracy measure is the
forward-test ledger (research/ledger.py). Selectivity is the main accuracy lever: most stocks will not get a BUY.
"""
from datetime import datetime, timezone

import pandas as pd

from . import fundamentals as fund_mod
from . import learned, ledger, regime as regime_mod, technical
from . import news as news_mod
from .common import DATA, FUND, MARKETS, RESEARCH, clean_json, load_daily, meta, read_json, safe, write_json

DISCLAIMER = ("Automated analysis of public, delayed data. Not investment advice. Conviction is not a probability. "
              "News and fundamentals could not be backtested; judge this system by its live track record.")

W = {"technical": 0.45, "regime": 0.15, "news": 0.20, "fundamentals": 0.15, "learned": 0.05}


def _chk(key, label, ok, detail, mandatory=False):
    return {"key": key, "label": label, "status": "na" if ok is None else "pass" if ok else "fail",
            "detail": detail, "mandatory": mandatory}


def cached(ticker: str, max_age_hours: float = 12) -> dict | None:
    r = read_json(RESEARCH / f"{safe(ticker)}.json")
    if not r:
        return None
    try:
        age = (datetime.now(timezone.utc) - datetime.fromisoformat(r["generated"])).total_seconds() / 3600
    except Exception:
        return None
    return r if age <= max_age_hours else None


def analyze(ticker: str, fetch: bool = True, force: bool = False) -> dict:
    m = meta(ticker)
    market = m["market"]
    if market not in MARKETS:
        return {"ok": False, "ticker": ticker, "error": "Research supports stocks on NSE, US and SGX (not indices/commodities)."}
    df = load_daily(ticker)
    if df is None:
        return {"ok": False, "ticker": ticker, "error": "No price data for this ticker."}
    bench = load_daily(MARKETS[market]["bench"])
    tech = technical.analyze(df, bench, market)
    if not tech["ok"]:
        return {"ok": False, "ticker": ticker, "error": tech["reason"]}
    reg = regime_mod.regime(market)

    dq = {"price": True, "news": False, "fundamentals": False}
    if fetch:
        try:
            news_mod.refresh(ticker, m["name"], m["symbol"], market, force=force)
        except Exception:
            pass
    ns = news_mod.summary(ticker)
    dq["news"] = ns["available"]
    if fetch:
        try:
            fu = fund_mod.get(ticker, force=force)
        except Exception:
            fu = {"available": False, "score": 0.0, "confidence": 0.0, "notes": ["Fundamentals unavailable"], "fields": {}}
    else:
        fu = read_json(FUND / f"{safe(ticker)}.json") or {"available": False, "score": 0.0, "confidence": 0.0,
                                                           "notes": ["Fundamentals not fetched"], "fields": {}}
    dq["fundamentals"] = bool(fu.get("available"))
    lrn = learned.signals(df, market)

    # earnings proximity
    days_to_earn = None
    ed = (fu.get("fields") or {}).get("earnings_date")
    if ed:
        try:
            days_to_earn = (pd.Timestamp(ed[:10]) - pd.Timestamp.today().normalize()).days
        except Exception:
            pass

    f = tech["flags"]
    mt = tech["metrics"]
    news_ok = None if ns["n"] < 3 else (ns["score"] >= -0.1 and not ns["red_flags"])
    fund_ok = None if (not fu.get("available") or fu.get("confidence", 0) < 0.3) else (True if fu["score"] >= 0 else False if fu["score"] <= -25 else None)
    checks = [
        _chk("weekly_trend", "Weekly trend up", f["weekly_up"], f"Weekly close {mt['weekly_close']:.2f} vs 30-week avg {mt['weekly_sma30']:.2f}", True),
        _chk("daily_trend", "Daily trend up", f["daily_up"], f"Close vs 50/200-day: {mt['sma50']:.2f} / {mt['sma200']:.2f}"),
        _chk("momentum", "Momentum healthy", f["momentum_ok"], f"RSI {mt['rsi']:.0f}, MACD histogram {mt['macd_hist']:.2f}"),
        _chk("rel_strength", "Beats the market (3-6m)", f["rs_ok"] if mt["rs_avg"] is not None else None,
             "n/a" if mt["rs_avg"] is None else f"{mt['rs_avg']:+.1f} pts vs {MARKETS[market]['bench']}", True),
        _chk("volume", "Volume supports", f["volume_ok"] if mt["vol_ratio_20_60"] is not None else None,
             "n/a" if mt["vol_ratio_20_60"] is None else f"20d/60d volume {mt['vol_ratio_20_60']:.2f}x"),
        _chk("risk_reward", "Reward / risk >= 1.5", f["rr_ok"], "no plan" if not tech["plan"] else f"RR 1:{tech['plan']['rr']:.1f}, risk {tech['plan']['risk_pct']:.1f}%"),
        _chk("extension", "Not over-extended", f["not_extended"], f"{mt['extension_atr']:.1f} ATR above 50-day"),
        _chk("news", "News (90 days) not negative", news_ok,
             f"{ns['n']} headlines, score {ns['score']:+.2f}" + (f", {len(ns['red_flags'])} red flag(s)" if ns["red_flags"] else "")),
        _chk("regime", "Market regime supportive", reg["score"] >= 0, f"{reg['label']}"),
        _chk("fundamentals", "Fundamentals acceptable", fund_ok, "; ".join(fu.get("notes", [])[:4]) or "n/a"),
    ]

    blockers = []
    if tech["liquid"] is False:
        blockers.append("Illiquid: average traded value below the minimum for this market")
    if tech["age_days"] > 6:
        blockers.append(f"Stale price data ({tech['age_days']} days old)")
    if ns["red_flags"]:
        blockers.append("Red-flag news in the last 30 days: " + ns["red_flags"][0]["title"][:90])
    if days_to_earn is not None and 0 <= days_to_earn <= 3:
        blockers.append(f"Earnings in {days_to_earn} day(s): event risk")
    if mt["atr_pct"] > 8:
        blockers.append(f"Too volatile (ATR {mt['atr_pct']:.1f}% of price)")

    n_conf = min(1.0, ns["n"] / 15.0)
    comp = {
        "technical": tech["score"] / 100.0,
        "regime": 0.5 * reg["score"],
        "news": ns["score"] * n_conf if ns["available"] else 0.0,
        "fundamentals": (fu["score"] / 100.0) * fu.get("confidence", 0.0) if fu.get("available") else 0.0,
        "learned": max(-1.0, min(1.0, 0.5 * sum(s["side"] for s in lrn["fired"]))),
    }
    comb = sum(W[k] * comp[k] for k in W)

    known = [c for c in checks if c["status"] != "na"]
    passes = sum(1 for c in known if c["status"] == "pass")
    frac = passes / len(known) if known else 0.0
    # evidence-agreement score: half strength of the weighted evidence, half share of checks agreeing with its direction
    agree = frac if comb >= 0 else 1.0 - frac
    conviction = int(min(99, round(100 * (0.5 * min(1.0, abs(comb) / 0.6) + 0.5 * agree))))
    mandatory_ok = all(c["status"] == "pass" for c in checks if c["mandatory"])

    if blockers:
        verdict = "AVOID"
    elif comb >= 0.35 and mandatory_ok and frac >= 0.75 and passes >= 6:
        verdict = "BUY" if reg["label"] != "risk-off" else "WATCH"
        if reg["label"] == "risk-off":
            blockers.append("Market regime is risk-off: BUY downgraded to WATCH")
    elif comb <= -0.35 and f["weekly_down"] and f["daily_down"]:
        verdict = "EXIT"
    elif comb >= 0.15:
        verdict = "WATCH"
    else:
        verdict = "HOLD"

    heads = {
        "BUY": f"BUY setup: {passes}/{len(known)} checks pass and trend, relative strength, news and market regime agree.",
        "WATCH": "Leaning positive but not enough agreement to act. Wait for the failed checks to turn.",
        "HOLD": "No edge right now. Evidence is mixed or flat.",
        "EXIT": "Clear downtrend with weak evidence. Existing holders should reassess; no new buying.",
        "AVOID": "Do not trade: " + (blockers[0] if blockers else "hard blocker"),
    }

    sig_hit = None
    try:
        sp = pd.read_parquet(DATA / "signals.parquet", columns=["ticker", "hit_rate", "hit_samples", "signal"])
        row = sp[sp["ticker"] == ticker]
        if len(row) and row.iloc[0]["hit_rate"] == row.iloc[0]["hit_rate"]:
            sig_hit = {"signal": row.iloc[0]["signal"], "hit_rate": float(row.iloc[0]["hit_rate"]), "samples": int(row.iloc[0]["hit_samples"])}
    except Exception:
        pass
    tr = ledger.track_record()
    evidence = {
        "stock_signal_history": sig_hit,
        "learned_strategies_active": [a["title"] for a in lrn["active"]],
        "track_record": {k: tr.get(k) for k in ("resolved", "win_rate", "avg_r", "alpha_pct", "reliable")},
        "notes": ["Technical rules are heuristics; only video strategies that beat random in backtests are active.",
                  "News/fundamental inputs cannot be backtested; accuracy is measured live in the Track record page."],
    }

    report = {
        "ok": True, "ticker": ticker, "symbol": m["symbol"], "name": m["name"], "market": market,
        "industry": m.get("industry") or (fu.get("fields") or {}).get("industry"), "currency": MARKETS[market]["currency"],
        "generated": datetime.now(timezone.utc).isoformat(), "asof": tech["asof"], "close": tech["close"],
        "change_pct": tech["change_pct"], "verdict": verdict, "conviction": conviction, "headline": heads[verdict],
        "checks": checks, "checks_summary": {"pass": passes, "known": len(known), "total": len(checks)},
        "blockers": blockers, "scores": {**{k: round(v, 3) for k, v in comp.items()}, "combined": round(comb, 3),
                                         "technical_raw": tech["score"]},
        "plan": tech["plan"] if verdict in ("BUY", "WATCH") else None,
        "technical": {k: tech[k] for k in ("score", "parts", "metrics", "levels")},
        "regime": reg, "news": ns, "fundamentals": fu, "learned": lrn, "earnings_in_days": days_to_earn,
        "evidence": evidence, "data_quality": dq, "disclaimer": DISCLAIMER,
    }
    report = clean_json(report)
    write_json(RESEARCH / f"{safe(ticker)}.json", report)
    return report
