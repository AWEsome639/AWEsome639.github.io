from pathlib import Path

P = Path(__file__).resolve().parent / 'r337-site.py'
s = P.read_text()
old = "assert out3.count('round-335') == 1"
new = "assert out3.count('round-335') == 0"
assert s.count(old) == 1
s = s.replace(old, new)
P.write_text(s)
print('fix r337-site', len(s.encode()))
