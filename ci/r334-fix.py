from pathlib import Path

p = Path(__file__).resolve().parent / "r334-site.py"
s = p.read_text()
bad = 'assert M2.count("<tr><td>") == 221, M2.count("<tr><td>")\nassert M2.count("<tr><td>") == 345\n'
good = 'assert sum(1 for l in ML if l.startswith("<tr><td>")) == 221\nassert M2.count("<tr><td>") == 345\n'
assert s.count(bad) == 1, s.count(bad)
p.write_text(s.replace(bad, good))
print("fixed", len(s.encode()), "->", len(p.read_text().encode()))
