"""Unattended video learning with the Claude API (Message Batches, 50% price) under a hard budget cap.

Each run (the supervisor calls it every 30 min):
  1. collect finished batches -> write data/knowledge/extracted/<channel>__<id>.json, add real cost from usage
  2. if no batch is in flight and budget allows, submit the next ready videos
       Shorts : frame contact sheets (images) + captions/local speech, synced by timestamp
       Long   : captions (frames are a later bonus)
  3. rebuild the knowledge base (learning/merge.py) when anything new arrived
Budget: spent (actual) + in-flight (estimated) + new (estimated) must stay <= cap. Cap lives in api_state.json.
Model: claude-opus-5-5 (user's choice, 2026-11-29). Batches cannot use server-side fallbacks, so a refusal is
recorded and skipped, not retried.
Usage: python learning/auto_learn.py [--max N] [--wait] [--dry-run] [--cap USD]
"""
import argparse
import base64
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import anthropic
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request

ROOT = Path(__file__).resolve().parent.parent
K = ROOT / "data" / "knowledge"
YT = ROOT / "data" / "youtube"
VDIR = K / "visual"
EXTRACTED = K / "extracted"
STATE = K / "api_state.json"
sys.path.insert(0, str(ROOT / "learning"))
sys.path.insert(0, str(ROOT / "data_pipeline"))

MODEL = "claude-opus-5-5"
# Opus 5.5 list price per 1M tokens; Batch API = 50% of these
PRICE = {"input": 4.00, "output": 20.00, "cache_write": 5.00, "cache_read": 0.40}
BATCH_DISCOUNT = 0.5
DEFAULT_CAP = 50.0
BATCH_SIZE = 20
EST_OUT_TOKENS = 5000          # JSON + adaptive thinking, conservative
TOKENS_PER_SHEET = 2450        # measured with count_tokens on 1260px contact sheets
TOKENS_PER_WORD = 4.0          # measured on Hindi captions
SYSTEM_TOKENS = 2500


def load_env() -> None:
    f = ROOT / ".env"
    if f.exists():
        for line in f.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


def log(msg: str) -> None:
    line = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(ROOT / "logs" / "auto_learn.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def load_state() -> dict:
    if STATE.exists():
        return json.loads(STATE.read_text(encoding="utf-8"))
    return {"cap_usd": DEFAULT_CAP, "spent_usd": 0.0, "batches": {}, "failed": {}, "done": 0}


def save_state(s: dict) -> None:
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(s, indent=1), encoding="utf-8")
    tmp.replace(STATE)


def cost_of(usage) -> float:
    inp = (usage.input_tokens or 0) * PRICE["input"]
    out = (usage.output_tokens or 0) * PRICE["output"]
    cw = (getattr(usage, "cache_creation_input_tokens", 0) or 0) * PRICE["cache_write"]
    cr = (getattr(usage, "cache_read_input_tokens", 0) or 0) * PRICE["cache_read"]
    return (inp + out + cw + cr) / 1e6 * BATCH_DISCOUNT


def system_blocks() -> list:
    schema = (ROOT / "learning" / "SCHEMA.md").read_text(encoding="utf-8")
    instructions = (
        "You turn Hindi trading videos into structured, faithful knowledge for a stock-research system.\n"
        "You receive the spoken words (YouTube captions or local speech-to-text, with [seconds] timestamps) and, for "
        "Shorts, contact sheets of video frames (6 frames per sheet, each labelled [mm:ss.s]). Match what is said with "
        "what is drawn on the chart at the same moment.\n"
        "Rules: extract only what the speaker says or shows; never add your own trading knowledge; quote exact "
        "entry / stop-loss / target rules with timestamps; mark visual-only or vague rules in caveats; mark testable "
        "only if the rule can be coded from OHLCV data. Speech-to-text Hindi can be garbled: say so in caveats.\n"
        "Respond with ONLY one JSON object following the schema below (no prose, no code fences). For Shorts with "
        "frames also include \"visual_observations\": a list of \"[mm:ss] what the chart shows\" notes for moments "
        "that matter.\n\n" + schema)
    return [{"type": "text", "text": instructions, "cache_control": {"type": "ephemeral"}}]


def speech_text(item: dict) -> tuple[str, int]:
    if item.get("captions"):
        segs = json.loads(Path(item["captions"]).read_text(encoding="utf-8"))["segments"]
        lines = [f"[{s['start']:.0f}] {s['text']}" for s in segs]
        src = "YouTube captions"
    else:
        segs = json.loads(Path(item["speech"]).read_text(encoding="utf-8"))
        lines = [f"[{s['start']:.0f}] {s['text']}" for s in segs]
        src = "local speech-to-text (may be garbled)"
    text = "\n".join(lines)
    return f"SPOKEN WORDS ({src}):\n{text}", len(text.split())


def build_request(item: dict) -> tuple[Request, float]:
    head = (f"VIDEO: {item['title']}\nCHANNEL: @{item['channel']}\nURL: https://www.youtube.com/watch?v={item['id']}\n"
            f"KEY: {item['channel']}__{item['id']}\nTYPE: {'Short' if item['short'] else 'long video'}\n")
    words_text, words = speech_text(item)
    content, sheets = [], []
    if item.get("frames_dir"):
        sheets = sorted(Path(item["frames_dir"]).glob("sheet_*.jpg"))
        for p in sheets:
            content.append({"type": "image", "source": {"type": "base64", "media_type": "image/jpeg",
                                                        "data": base64.standard_b64encode(p.read_bytes()).decode()}})
    content.append({"type": "text", "text": head + f"FRAMES: {len(sheets)} contact sheets above.\n\n" + words_text})
    est_in = SYSTEM_TOKENS + len(sheets) * TOKENS_PER_SHEET + words * TOKENS_PER_WORD
    est = (est_in * PRICE["input"] + EST_OUT_TOKENS * PRICE["output"]) / 1e6 * BATCH_DISCOUNT
    req = Request(custom_id=f"{item['channel']}__{item['id']}"[:64],
                  params=MessageCreateParamsNonStreaming(
                      model=MODEL, max_tokens=16000, system=system_blocks(),
                      output_config={"effort": "medium"},
                      messages=[{"role": "user", "content": content}]))
    return req, est


def parse_json(text: str) -> dict | None:
    t = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    a, b = t.find("{"), t.rfind("}")
    if a < 0 or b <= a:
        return None
    try:
        return json.loads(t[a:b + 1])
    except json.JSONDecodeError:
        return None


def collect(client, state: dict) -> int:
    new = 0
    for bid, b in list(state["batches"].items()):
        if b.get("collected"):
            continue
        batch = client.messages.batches.retrieve(bid)
        b["status"] = batch.processing_status
        if batch.processing_status != "ended":
            continue
        items = {i["custom_id"]: i for i in b["items"]}
        batch_cost = 0.0
        for res in client.messages.batches.results(bid):
            cid = res.custom_id
            it = items.get(cid, {})
            if res.result.type != "succeeded":
                state["failed"][cid] = res.result.type
                log(f"  {cid}: {res.result.type}")
                continue
            msg = res.result.message
            c = cost_of(msg.usage)
            batch_cost += c
            if msg.stop_reason == "refusal":
                state["failed"][cid] = "refusal"
                log(f"  {cid}: refusal ({getattr(msg.stop_details, 'category', None)}) ${c:.3f}")
                continue
            text = "".join(bl.text for bl in msg.content if bl.type == "text")
            data = parse_json(text)
            if not data or "strategies" not in data:
                state["failed"][cid] = "unparseable" if msg.stop_reason != "max_tokens" else "max_tokens"
                log(f"  {cid}: could not parse JSON ({msg.stop_reason}) ${c:.3f}")
                continue
            data["key"] = cid
            data["method"] = f"api:{MODEL} ({it.get('method', 'captions')})"
            data["cost_usd"] = round(c, 4)
            (EXTRACTED / f"{cid}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            new += 1
            log(f"  {cid}: learned ({data.get('video_type')}, usefulness {data.get('usefulness')}, "
                f"{len(data.get('strategies', []))} rules) ${c:.3f}")
        state["spent_usd"] = round(state["spent_usd"] + batch_cost, 4)
        state["done"] += new
        b.update(collected=True, actual_usd=round(batch_cost, 4), ended=datetime.now(timezone.utc).isoformat())
        log(f"batch {bid} collected: actual ${batch_cost:.2f} (estimated ${b['est_usd']:.2f}); total spent ${state['spent_usd']:.2f}")
    return new


def ready_items(state: dict) -> list[dict]:
    import interpret_queue
    interpret_queue.main()                      # refreshes data/knowledge/ready.json
    ready = json.loads((K / "ready.json").read_text(encoding="utf-8"))
    in_flight = {i["custom_id"] for b in state["batches"].values() if not b.get("collected") for i in b["items"]}
    out = []
    for r in ready:
        cid = f"{r['channel']}__{r['id']}"
        if cid in in_flight or cid in state["failed"]:
            continue
        r["method"] = "captions + frames (synced)" if r.get("frames_dir") else (
            "captions" if r.get("captions") else "local speech")
        out.append(r)
    return out


def submit(client, state: dict, max_items: int, dry: bool) -> None:
    if any(not b.get("collected") for b in state["batches"].values()):
        log("a batch is still in flight; not submitting a new one")
        return
    cap = float(state["cap_usd"])
    pending = sum(b["est_usd"] for b in state["batches"].values() if not b.get("collected"))
    room = cap - state["spent_usd"] - pending
    reqs, meta, total = [], [], 0.0
    for item in ready_items(state)[:max_items]:
        req, est = build_request(item)
        if total + est > room:
            log(f"budget stop: spent ${state['spent_usd']:.2f} + next ${total + est:.2f} would pass cap ${cap:.2f}")
            break
        reqs.append(req)
        meta.append({"custom_id": req["custom_id"], "est_usd": round(est, 4), "method": item["method"]})
        total += est
    if not reqs:
        log("nothing to submit (no ready videos or no budget)")
        return
    if dry:
        log(f"DRY RUN: would submit {len(reqs)} videos, estimated ${total:.2f}")
        for m in meta:
            log(f"  {m['custom_id']} ~${m['est_usd']:.3f} ({m['method']})")
        return
    batch = client.messages.batches.create(requests=reqs)
    state["batches"][batch.id] = {"created": datetime.now(timezone.utc).isoformat(), "items": meta,
                                  "est_usd": round(total, 4), "status": batch.processing_status}
    log(f"submitted batch {batch.id}: {len(reqs)} videos, estimated ${total:.2f} (cap ${cap:.2f}, spent ${state['spent_usd']:.2f})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=BATCH_SIZE)
    ap.add_argument("--wait", action="store_true", help="poll until the submitted batch ends, then collect")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--cap", type=float, help="set the total budget cap in USD")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    load_env()
    (ROOT / "logs").mkdir(exist_ok=True)
    state = load_state()
    if a.cap is not None:
        state["cap_usd"] = a.cap
    if not os.getenv("ANTHROPIC_API_KEY"):
        log("ANTHROPIC_API_KEY missing in .env - skipping")
        return
    client = anthropic.Anthropic(max_retries=3, timeout=600)
    try:
        new = collect(client, state)
        save_state(state)
        submit(client, state, a.max, a.dry_run)
        save_state(state)
        while a.wait and any(not b.get("collected") for b in state["batches"].values()):
            time.sleep(60)
            new += collect(client, state)
            save_state(state)
        if new:
            import merge
            merge.run()
            log(f"knowledge base rebuilt (+{new} videos)")
    except anthropic.AuthenticationError:
        log("authentication failed: check / rotate ANTHROPIC_API_KEY in .env")
    except anthropic.PermissionDeniedError as e:
        log(f"permission denied: {str(e)[:200]}")
    except anthropic.RateLimitError:
        log("rate limited; will retry next run")
    except anthropic.APIStatusError as e:
        log(f"API error {e.status_code}: {str(e)[:200]}")
    except anthropic.APIConnectionError:
        log("network error; will retry next run")
    finally:
        save_state(state)
    log(f"budget: spent ${state['spent_usd']:.2f} of ${state['cap_usd']:.2f}; learned via API so far: {state['done']}")


if __name__ == "__main__":
    main()
