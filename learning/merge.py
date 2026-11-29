"""Merge per-video extractions into knowledge/ (committed, English summaries only).

Outputs:
  knowledge/strategies.md   - every strategy card, grouped by concept, with source video + timestamp
  knowledge/principles.md   - risk management, psychology and system ideas (deduplicated by text)
  knowledge/index.json      - machine-readable list of all strategies (for codifying)
"""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXTRACTED = ROOT / "data" / "knowledge" / "extracted"
OUT = ROOT / "knowledge"


def load():
    items = []
    for f in sorted(EXTRACTED.glob("*.json")):
        try:
            items.append(json.loads(f.read_text(encoding="utf-8")))
        except json.JSONDecodeError as e:
            print("bad json", f.name, e)
    return items


def vid_url(key: str, ts: str | None = None) -> str:
    vid = key.split("__", 1)[1]
    url = f"https://www.youtube.com/watch?v={vid}"
    if ts and ts.strip("[]").count(":") == 1:
        m, s = ts.strip("[]").split(":")
        if m.isdigit() and s.isdigit():
            url += f"&t={int(m) * 60 + int(s)}s"
    return url


def run():
    OUT.mkdir(exist_ok=True)
    items = load()
    index, groups = [], defaultdict(list)
    for it in items:
        for s in it.get("strategies", []):
            s = {**s, "source": it["key"], "source_title": it.get("title"), "usefulness": it.get("usefulness")}
            index.append(s)
            concept = (s.get("concepts") or s.get("indicators") or ["general"])[0]
            groups[str(concept).lower()].append(s)

    md = ["# Strategy Knowledge Base", "",
          f"Extracted from {len(items)} transcripts. Claims are hypotheses until backtested (see `knowledge/backtests.md`).", ""]
    for concept in sorted(groups, key=lambda k: -len(groups[k])):
        md.append(f"## {concept.title()} ({len(groups[concept])})")
        for s in groups[concept]:
            md += [f"### {s.get('name')}",
                   f"- **Style / TF:** {s.get('style')} · {', '.join(s.get('timeframes') or [])}",
                   f"- **Indicators / concepts:** {', '.join((s.get('indicators') or []) + (s.get('concepts') or []))}",
                   f"- **Setup:** {s.get('setup')}",
                   f"- **Entry:** {s.get('entry')}",
                   f"- **Stop loss:** {s.get('stop_loss')}",
                   f"- **Target:** {s.get('target')}",
                   f"- **Filters:** {s.get('filters')}",
                   f"- **Testable:** {s.get('testable')} — {s.get('code_hint')}",
                   f"- **Claimed:** {s.get('claimed_performance')}",
                   f"- **Source:** [{s.get('source_title')}]({vid_url(s['source'], s.get('timestamp'))}) {s.get('timestamp') or ''}",
                   ""]
    (OUT / "strategies.md").write_text("\n".join(md), encoding="utf-8")

    def dedup(field):
        seen, out = set(), []
        for it in items:
            for x in it.get(field, []) or []:
                k = str(x).lower().strip()[:80]
                if k not in seen:
                    seen.add(k)
                    out.append((str(x), it["key"]))
        return out

    pr = ["# Trading Principles & System Ideas", ""]
    for field, title in (("risk_management", "Risk management"), ("psychology", "Psychology & discipline"),
                         ("system_ideas", "Ideas to improve the platform"), ("caveats", "Caveats noted")):
        rows = dedup(field)
        pr.append(f"## {title} ({len(rows)})")
        pr += [f"- {x}  _(src: {k.split('__')[1]})_" for x, k in rows]
        pr.append("")
    (OUT / "principles.md").write_text("\n".join(pr), encoding="utf-8")

    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    types = defaultdict(int)
    for it in items:
        types[it.get("video_type")] += 1
    print(f"{len(items)} videos | {len(index)} strategies | testable: {sum(1 for s in index if s.get('testable'))} | types: {dict(types)}")


if __name__ == "__main__":
    run()
