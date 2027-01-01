import os
import sys
from pathlib import Path

SB = '\u3000'

ROOT = Path(__file__).resolve().parent.parent

mp = ROOT / 'map.html'
nw = ROOT / 'now.html'
ix = ROOT / 'index.html'

m = mp.read_text(encoding='utf-8')
n = nw.read_text(encoding='utf-8')
i = ix.read_text(encoding='utf-8')

# ---------- map.html ----------
MROW = ('<tr><td>316</td><td><code>docs/rounds/index-tail.md</code>、'
        '<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、'
        '<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
        '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-316.md</code>、'
        '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
        '<td>索引两页接上第 315 行、补记页到 112,605、主索引 123,238、份数句到二百八十份；'
        '站点三页一笔到 98,121 / 21,908 / 37,717，Now 四卡换 312–315、台账句到一百六十六条、'
        '十一万二千六百零五字节；四份描述型台账分两支收口到十六页合计 395,680；建档 2,965；'
        '这一轮六处栽在同一件事：整页或整档的计数先猜数再撞墙，往后一律写旧值加 k</td></tr>')

ML = m.split('\n')
mi = [k for k, l in enumerate(ML) if l.startswith('<tr><td>315</td>')]
assert len(mi) == 1, mi
mm = mi[0]
assert ML[mm + 1].startswith('    </table>'), repr(ML[mm + 1][:20])
assert MROW not in m
old_m = m.count('<tr><td>316</td>')
ML2 = ML[:mm + 1] + [MROW] + ML[mm + 1:]
new_m = '\n'.join(ML2)
assert new_m.count('<tr><td>316</td>') == old_m + 1

OLD_TAIL = '表已排到第 315 行，'
NEW_TAIL = '表已排到第 316 行，'
assert new_m.count(OLD_TAIL) == 1
new_m = new_m.replace(OLD_TAIL, NEW_TAIL)
OLD_LAST = '第 315 行是 Round 316 补的，'
NEW_LAST = '第 315 行是 Round 316 补的，第 316 行是 Round 317 补的，'
assert new_m.count(OLD_LAST) == 1
new_m = new_m.replace(OLD_LAST, NEW_LAST)
assert new_m.count('第 316 行是 Round 317 补的') == 1

# ---------- now.html ----------
NL = n.split('\n')
assert NL[95].startswith('      <li><b>台账</b><span>'), NL[95][:30]
LEDGER = NL[95]
pairs = [
    ('<code>round-315.md</code>', '<code>round-316.md</code>'),
    ('共二百八十份', '共二百八十一份'),
    ('一百六十六条', '一百六十七条'),
    ('十一万二千六百零五字节', '十一万四千零一字节'),
    ('已排到第 315 行', '已排到第 316 行'),
]
for a, b in pairs:
    assert LEDGER.count(a) == 1, a
    LEDGER = LEDGER.replace(a, b)
assert LEDGER.count('<code>round-316.md</code>') == 1
assert LEDGER.count('二百八十一份') == 1

cards = [k for k, l in enumerate(NL) if l.startswith('<li><a class="round" href=')]
assert len(cards) == 4, cards
CARD = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
        'round-316.md"><b>Round 316</b>' + SB +
        '索引两页接上第 315 行、份数句到二百八十份（<code>914424f</code>）；'
        '站点三页一笔到 98,121 / 21,908 / 37,717（<code>f95956a</code>）；'
        '四份描述型台账分两支收口到 395,680（<code>9ad292f</code> / <code>964bec4</code>）；'
        '建档 2,965（<code>230bc43</code>）；另记：整页计数先解量，别猜。</li>')
assert CARD not in n
NL.insert(cards[0], CARD)
stale = [k for k, l in enumerate(NL) if l.startswith('<li><a class="round" href=') and 'round-312.md' in l]
assert len(stale) == 1, stale
NL.pop(stale[0])
NL[95] = LEDGER
again = [k for k, l in enumerate(NL) if l.startswith('<li><a class="round" href=')]
assert len(again) == 4, again
assert NL[again[0]].count('round-316.md') >= 1
assert '<li><a class="round" href=' in NL[again[0]]
new_n = '\n'.join(NL)
assert new_n.count('round-312.md') == n.count('round-312.md') - 1
assert new_n.count('<code>round-316.md</code>') == n.count('<code>round-316.md</code>') + 1

# ---------- index.html ----------
IL = i.split('\n')
assert IL[126].lstrip().startswith('<b>Latest:</b> '), IL[126][:30]
assert IL[126].count('再记 R315') == 1
SEG = (' 再记 R316：索引两页接上第 315 行、到 112,605 / 123,238（<code>914424f</code>）；'
       '站点三页一笔到 98,121 / 21,908 / 37,717（<code>f95956a</code>），now 反而短了 27 字节；'
       '四份描述型台账分两支收口到 395,680（<code>9ad292f</code> / <code>964bec4</code>），'
       '建档 2,965（<code>230bc43</code>）。另记：整页计数先解量，别猜。')
assert SEG not in i
IL[126] = IL[126] + SEG
ri = [k for k, l in enumerate(IL) if '分轮记录见第 315 轮' in l]
assert len(ri) == 1, ri
rr = ri[0]
n315 = IL[rr].count('315')
n316 = IL[rr].count('316')
assert n315 == 3, n315
IL[rr] = IL[rr].replace('315', '316')
assert IL[rr].count('315') == 0
assert IL[rr].count('316') == n316 + n315
assert IL[rr].count('round-316') == 2
new_i = '\n'.join(IL)
assert new_i.count('round-316') == i.count('round-316') + 2

if os.environ.get('DRY'):
    print('map', len(m.encode()), '->', len(new_m.encode()))
    print('now', len(n.encode()), '->', len(new_n.encode()))
    print('index', len(i.encode()), '->', len(new_i.encode()))
    sys.exit(0)

mp.write_text(new_m, encoding='utf-8')
nw.write_text(new_n, encoding='utf-8')
ix.write_text(new_i, encoding='utf-8')
print('map', len(new_m.encode()))
print('now', len(new_n.encode()))
print('index', len(new_i.encode()))
