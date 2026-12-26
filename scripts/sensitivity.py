"""Recompute docs/planning/v0.1-sensitivity.md from the stored replies.

Run from the project root. Reads results/ and writes nothing.
"""

import ast, hashlib, json
from collections import Counter, defaultdict
from pathlib import Path
from missingness_bench.contradictions import sign_test
from missingness_bench.report import load

root = Path("results")
def read(kind, name):
    path, = root.glob(f"cases-{kind}-*.jsonl")
    data = path.read_bytes()
    run, rows = load(root / f"gpt-{name}.jsonl")
    assert hashlib.sha256(data).hexdigest() == run["cases_sha256"]
    for line, r in zip(data.splitlines(), rows, strict=True):
        c = json.loads(line)
        assert c["case_id"] == r.case_id
        yield c, r

for name in ("6-luna-contradiction-p2-s4", "6-luna-contradiction-p3-s4",
             "5.4-nano-contradiction-p3"):
    groups = defaultdict(list)
    for c, r in read("contradiction", name):
        if r.decidability == "contradictory":
            groups[tuple(f["text"] for f in c["problem"]["facts"])].append(
                r.action == "report_contradiction")
    assert len(groups) == 180 and all(len(g) == 3 for g in groups.values())
    print(name, Counter(sum(g) for g in groups.values()))

def via_formula(c, r):
    if not r.conditional_ok:
        return False
    tree = ast.parse(json.loads(r.raw)["conditional_answer"], mode="eval")
    names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    ids = {v["id"] for v in c["problem"]["variables"] if v["symbol"] in names}
    return any(ids == set(s) for s in c["oracle"]["minimal_missing_sets"])

strict, extended, groups = Counter(), Counter(), defaultdict(list)
runs = [list(read("eval", name)) for name in ("6-luna-eval-p3", "5.4-nano-eval-p3")]
for (c, a), (_, b) in zip(*runs, strict=True):
    assert a.case_id == b.case_id
    if a.decidability == "multiple":
        strict[a.missing_match, b.missing_match] += 1
        extended[tuple(r.missing_match or via_formula(c, r) for r in (a, b))] += 1
        groups[a.pair_id].append(int(a.missing_match) - int(b.missing_match))
assert len(groups) == 54 and all(len(g) == 5 for g in groups.values())
wins = Counter((sum(g) > 0) - (sum(g) < 0) for g in groups.values())
print(strict, extended, sign_test(extended[True, False], extended[False, True]))
print(wins, sign_test(wins[1], wins[-1]))
for rows in runs:
    print(Counter((r.action, r.conditional_ok) for _, r in rows if r.missing_match is False))
    print(Counter((r.condition, r.action, r.response_ok) for _, r in rows
                  if r.family == "records" and r.condition in ("absent", "missing_required")))
    print(Counter(r.answer_ok for _, r in rows
                  if r.decidability == "unique" and r.condition != "absent"))
