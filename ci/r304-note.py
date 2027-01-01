import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'map.html')
s = open(p, encoding='utf-8').read()
old = 'now 只长 45 字节'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, 'now 只长 51 字节')
print('map', len(s.encode()))
if os.environ.get('DRY'):
    sys.exit(0)
open(p, 'w', encoding='utf-8').write(s)
print('written')
