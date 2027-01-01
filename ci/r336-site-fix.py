from pathlib import Path

P = Path(__file__).resolve().parent / 'r336-site.py'
s = P.read_text()
old = "('（333 与 332）', '（334 与 333）')"
new = "('（334 与 332）', '（334 与 333）')"
assert s.count(old) == 1
s = s.replace(old, new)
P.write_text(s)
print('fix r336-site', len(s.encode()))
