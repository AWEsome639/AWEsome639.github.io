import hashlib
import os
import sys

MAP = 'map.html'
DRY = os.environ.get('DRY') == '1'
EXPECT = 174916

m = open(MAP, encoding='utf-8').read()
assert len(m.encode()) == 174848, len(m.encode())

M = m.split('\n')
assert len(M) == 666, len(M)
assert M[584].startswith('<tr><td>407</td>'), M[584][:40]
assert M[585].startswith('<tr><td>408</td>'), M[585][:40]
assert M[586] == '    </table>', M[586]
assert M[587].startswith('    <p style="margin-top:14px">表已排到第 406 行'), M[587][:80]
assert '第 406 行是 Round 410 补的，' in M[587]

CAP_OLD = '表已排到第 406 行'
CAP_NEW = '表已排到第 408 行'
ANCHOR = '第 406 行是 Round 410 补的，'
TAIL_ADD = '第 407 行是 Round 411 补的，第 408 行是 Round 412 补的，'

assert M[587].count(ANCHOR) == 1, M[587].count(ANCHOR)
M[587] = M[587].replace(CAP_OLD, CAP_NEW, 1).replace(ANCHOR, ANCHOR + TAIL_ADD, 1)
m_new = '\n'.join(M)

print('map %d -> %d %+d' % (len(m.encode()), len(m_new.encode()), len(m_new.encode()) - len(m.encode())))
print('tail add %d bytes' % len(TAIL_ADD.encode()))
if DRY:
    print('sha1', hashlib.sha1(m_new.encode()).hexdigest()[:10])
    sys.exit(0)

assert len(m_new.encode()) == EXPECT, len(m_new.encode())
open(MAP, 'w', encoding='utf-8').write(m_new)
print('written')
