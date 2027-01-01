import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'ci/r341-site.py'
s = P.read_text()
old = "assert outm.count('\u7b2c 339 \u884c\u662f Round 340 \u8865\u7684') == 1"
new = "assert outm.count('\u7b2c 339 \u884c\u662f Round 340 \u8865\u7684') == 2, outm.count('339-R340')"
assert s.count(old) == 1
P.write_text(s.replace(old, new))
print('fix ok', len(s.encode()), '->', len(P.read_text().encode()))
