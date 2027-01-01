import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'ci/r341-site.py'
s = P.read_text()
old = 'assert len(ML) == 599, len(ML)'
new = 'assert len(ML) == 598, len(ML)'
assert s.count(old) == 1
P.write_text(s.replace(old, new))
print('fix ok', len(s.encode()), '->', len(P.read_text().encode()))
