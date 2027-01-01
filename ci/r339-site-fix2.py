from pathlib import Path

P = Path(__file__).resolve().parent / 'r339-site.py'
s = P.read_text()
old = 'cs = c2[0]'
new = 'assert len(c2) == 3, c2\ncs = c2[1]'
assert s.count(old) == 1, s.count(old)
P.write_text(s.replace(old, new))
print('patched2', len(s.encode()))
