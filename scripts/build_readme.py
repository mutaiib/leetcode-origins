# Rebuild the README table from data/problems.csv.
# Usage: python3 scripts/build_readme.py
import csv, sys
repo = sys.argv[1] if len(sys.argv) > 1 else "."
titles = {1:"Two Sum",11:"Container With Most Water",167:"Two Sum II",85:"Maximal Rectangle",496:"Next Greater Element I",224:"Basic Calculator",37:"Sudoku Solver"}
rows = list(csv.DictReader(open(f"{repo}/data/problems.csv")))
for r in rows: titles[int(r["leetcode_id"])] = r["title"]
order = {"found":0,"partial":1,"missing":2}
rows.sort(key=lambda r: int(r["leetcode_id"]))
lines = ["| # | Problem | Difficulty | Compares to | Origin type | Earliest source | Year | Trace status | Confidence |",
         "|---|---------|------------|-------------|-------------|-----------------|------|--------------|------------|"]
for r in rows:
    comp = ", ".join(f"{c} {titles.get(int(c),'')}".strip() for c in r["compares_to"].split(";") if c)
    lines.append(f"| {r['leetcode_id']} | [{r['title']}]({r['page']}) | {r['difficulty']} | {comp} | {r['origin_type']} | {r['earliest_source_short']} | {r['year_first_posed'] or 'Not found'} | {r['trace_status']} | {r['confidence']} |")
counts = {k: sum(r['trace_status'].startswith(k) for r in rows) for k in order}
summary = f"{len(rows)} problems so far: {counts['found']} found, {counts['partial']} partial, {counts['missing']} missing."
p = f"{repo}/README.md"; s = open(p).read()
a = s.index("## The table"); b = s.index("Click a problem")
s = s[:a] + "## The table\n\n" + summary + "\n\n" + "\n".join(lines) + "\n\n" + s[b:]
open(p, "w").write(s)
