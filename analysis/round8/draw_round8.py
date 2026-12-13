"""The draw of the round-8 questions: the EBD of engine commit 1e36265 (V1 to V3) against the
baseline, on questions nobody looked at while EBD was changed.

Rule, fixed on 2026-12-13 before this script was first run:
  eligible are the ResearchRubrics questions not used in rounds 1 to 7 (26 questions) whose
  exploration label is Medium or High (the filter of every earlier draw);
  the eligible questions are sorted by sample_id and random.Random(691).sample takes sixteen;
  they get the ids q27.. in the order of their sample_id.
The draw is run once. Nothing is redrawn and no question is dropped after the draw.

Usage: python -I draw_round8.py <processed_data.jsonl> <round5 draw16.json> <out.json>
"""
import collections
import json
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")
rows = [json.loads(line) for line in open(sys.argv[1], encoding="utf-8") if line.strip()]
USED = ["684397d188c1deceb49af335", "6847465956a0f6376a605387", "683a58c9a7e7fe4e76958478",
        "6847465956a0f6376a60545c", "6847465956a0f6376a605440", "6847465956a0f6376a60542a",
        "6847465956a0f6376a605451", "6847465956a0f6376a6053f2", "6847465956a0f6376a6054a7",
        "6847465956a0f6376a6053bb"]
USED += [d["sample_id"] for d in json.load(open(sys.argv[2], encoding="utf-8"))]
assert len(set(USED)) == 26 and len({r["sample_id"] for r in rows} & set(USED)) == 26
eligible = sorted((r for r in rows if r["sample_id"] not in USED and r["exploration"] in ("Medium", "High")), key=lambda r: r["sample_id"])
print(len(rows), "questions,", len(eligible), "eligible")
print("eligible by domain:", dict(sorted(collections.Counter(r["domain"] for r in eligible).items())))
print("eligible by breadth:", dict(sorted(collections.Counter(r["conceptual_breadth"] for r in eligible).items())))

taken = random.Random(691).sample(eligible, 16)
out = []
for n, r in enumerate(sorted(taken, key=lambda r: r["sample_id"]), 27):
    ws = [c["weight"] for c in r["rubrics"]]
    out.append({"id": "q%d" % n, "sample_id": r["sample_id"], "domain": r["domain"],
                "breadth": r["conceptual_breadth"], "nesting": r["logical_nesting"], "exploration": r["exploration"],
                "criteria": len(ws), "positive_weight_sum": sum(w for w in ws if w > 0),
                "negative_criteria": sum(1 for w in ws if w < 0), "prompt": r["prompt"], "rubrics": r["rubrics"]})
print("\ndrawn by domain:", dict(sorted(collections.Counter(r["domain"] for r in out).items())))
print("drawn by breadth:", dict(sorted(collections.Counter(r["breadth"] for r in out).items())))
for rec in out:
    print("%-4s %-30s breadth %-8s nesting %-12s exploration %-6s | %2d criteria, +weights %3g, %d negative | %4d words | %s" % (
        rec["id"], rec["domain"], rec["breadth"], rec["nesting"], rec["exploration"], rec["criteria"],
        rec["positive_weight_sum"], rec["negative_criteria"], len(rec["prompt"].split()), rec["sample_id"]))
json.dump(out, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
