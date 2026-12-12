"""The draw of the round-5 questions: does EBD do better on broad questions?

Rule, fixed on 2026-12-12 before this script was first run:
  eligible are the ResearchRubrics questions not used in rounds 1 to 4 whose exploration label is
  Medium or High (the filter of every earlier draw);
  the broad group is every eligible question labelled conceptual_breadth High: all of them, no draw;
  the comparison group comes from the same domains: one generator, random.Random(691); for each
  domain that has a broad question, in alphabetical order, the candidates are the eligible
  questions of that domain labelled conceptual_breadth Simple, sorted by sample_id, and
  rng.sample takes as many as the domain has broad questions, or all candidates if there are fewer;
  the questions get the ids q11.. in the order of their sample_id, so an id says nothing about the group.
The draw is run once. Nothing is redrawn.

Usage: python -I draw_round5.py <processed_data.jsonl> <out.json>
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
assert len({r["sample_id"] for r in rows} & set(USED)) == 10
eligible = [r for r in rows if r["sample_id"] not in USED and r["exploration"] in ("Medium", "High")]

broad = [r for r in eligible if r["conceptual_breadth"] == "High"]
per_domain = collections.Counter(r["domain"] for r in broad)
rng = random.Random(691)
comparison = []
for domain in sorted(per_domain):
    pool = sorted((r for r in eligible if r["domain"] == domain and r["conceptual_breadth"] == "Simple"),
                  key=lambda r: r["sample_id"])
    k = min(per_domain[domain], len(pool))
    taken = rng.sample(pool, k)
    comparison += taken
    print("%-30s broad %d | Simple candidates %d | taken %d" % (domain, per_domain[domain], len(pool), k))

group = {r["sample_id"]: "broad" for r in broad}
group.update({r["sample_id"]: "comparison" for r in comparison})
assert len(group) == len(broad) + len(comparison)
out = []
for n, r in enumerate(sorted(broad + comparison, key=lambda r: r["sample_id"]), 11):
    ws = [c["weight"] for c in r["rubrics"]]
    out.append({"id": "q%d" % n, "sample_id": r["sample_id"], "group": group[r["sample_id"]], "domain": r["domain"],
                "breadth": r["conceptual_breadth"], "nesting": r["logical_nesting"], "exploration": r["exploration"],
                "criteria": len(ws), "positive_weight_sum": sum(w for w in ws if w > 0),
                "negative_criteria": sum(1 for w in ws if w < 0), "prompt": r["prompt"], "rubrics": r["rubrics"]})
print("\n%d broad, %d comparison" % (len(broad), len(comparison)))
for rec in out:
    print("%-4s %-10s %-30s breadth %-8s nesting %-12s exploration %-6s | %2d criteria, +weights %3g, %d negative | %4d words | %s" % (
        rec["id"], rec["group"], rec["domain"], rec["breadth"], rec["nesting"], rec["exploration"], rec["criteria"],
        rec["positive_weight_sum"], rec["negative_criteria"], len(rec["prompt"].split()), rec["sample_id"]))
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
