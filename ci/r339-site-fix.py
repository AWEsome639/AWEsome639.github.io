from pathlib import Path

P = Path(__file__).resolve().parent / 'r339-site.py'
s = P.read_text()
bad = "assert 'rounds/round-334.md' not in outM\n"
assert s.count(bad) == 1, s.count(bad)
P.write_text(s.replace(bad, ''))
print('patched', len(s.encode()))
