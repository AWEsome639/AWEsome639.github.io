import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'
SB = '\u3000'

MAP_ROW = '<tr><td>315</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-315.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 314 行、补记页到 111,127、主索引 122,150、份数句到二百七十九份；站点三页一笔到 97,246 / 21,935 / 37,319，Now 四卡换 311–314、台账句到一百六十五条、十一万一千一百二十七字节；四份描述型台账分两支收口到十六页合计 394,434；建档 2,904；这一轮栽在载荷源头：断言常数又手打一处，站点载荷还漏抄末尾一行断言</td></tr>'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-315.md"><b>Round 315</b>' + SB + '索引两页接上第 314 行、份数句到二百七十九份（<code>61c6ca6</code>）；站点三页一笔到 97,246 / 21,935 / 37,319（<code>b47bc3e</code>）；四份描述型台账分两支收口到 394,434（<code>ec9e07b</code> / <code>cf3f6ef</code>）；建档 2,904（<code>2693230</code>）；另记：断言常数从旧值解量，回执不等先 diff 认字。</li>'

SEG = ' 再记 R315：索引两页接上第 314 行、到 111,127 / 122,150（<code>61c6ca6</code>）；站点三页一笔到 97,246 / 21,935 / 37,319（<code>b47bc3e</code>），now 只长了 31 字节；四份描述型台账分两支收口到 394,434（<code>ec9e07b</code> / <code>cf3f6ef</code>），建档 2,904（<code>2693230</code>）。另记：断言里的常数写成旧值加一，别手打。'

# ---------- map.html ----------
m = MAP.read_text(encoding='utf-8')
A = m.split('\n')
rows = [i for i, l in enumerate(A) if l.startswith('<tr><td>314</td>')]
assert len(rows) == 1, rows
j = rows[0]
assert A[j + 1].startswith('    </table>'), A[j + 1][:20]
assert m.count('<tr><td>315</td>') == 0
A.insert(j + 1, MAP_ROW)
ps = [i for i, l in enumerate(A) if l.startswith('    <p style="margin-top:14px">表已排到第 314 行')]
assert len(ps) == 1, ps
k = ps[0]
assert A[k].count('表已排到第 314 行') == 1
A[k] = A[k].replace('表已排到第 314 行', '表已排到第 315 行')
tail_anchor = '第 314 行是 Round 315 补的'
assert A[k].count(tail_anchor) == 1, A[k].count(tail_anchor)
A[k] = A[k].replace(tail_anchor, tail_anchor + '，第 315 行是 Round 316 补的')
new_m = '\n'.join(A)
assert new_m.count('表已排到第 315 行') == 1
assert new_m.count('第 315 行是 Round 316 补的') == 1

# ---------- now.html ----------
n = NOW.read_text(encoding='utf-8')
B = n.split('\n')
line = B[95]
assert line.count('<code>round-314.md</code>') == 1, line.count('<code>round-314.md</code>')
assert line.count('（R36 起共二百七十九份）') == 1
assert line.count('一百六十五条、十一万一千一百二十七字节，已排到第 314 行') == 1
line = line.replace('<code>round-314.md</code>', '<code>round-315.md</code>')
line = line.replace('（R36 起共二百七十九份）', '（R36 起共二百八十份）')
line = line.replace('一百六十五条、十一万一千一百二十七字节，已排到第 314 行', '一百六十六条、十一万二千六百零五字节，已排到第 315 行')
B[95] = line
cards = [i for i, l in enumerate(B) if l.startswith('<li><a class="round" href')]
assert len(cards) == 4, cards
assert 'round-314.md' in B[cards[0]] and 'round-311.md' in B[cards[3]]
assert n.count('<li><a class="round" href') == 4
B.insert(cards[0], CARD)
keep = [i for i, l in enumerate(B) if l.startswith('<li><a class="round" href')]
tgt = [i for i in keep if 'round-311.md' in B[i]]
assert len(tgt) == 1, tgt
del B[tgt[0]]
new_n = '\n'.join(B)
after = [l for l in new_n.split('\n') if l.startswith('<li><a class="round" href')]
assert len(after) == 4, len(after)
assert 'round-315.md' in after[0] and 'round-312.md' in after[3], after[0][:80]
assert new_n.count('round-311.md') == 0
assert new_n.count('round-315.md') == 2, new_n.count('round-315.md')
assert new_n.count('表已排到') == 0

# ---------- index.html ----------
c = IDX.read_text(encoding='utf-8')
C = c.split('\n')
lat = 126
anchor = '另记：根目录别按层数循环数，`.parent` 那一次已经算过了。'
assert C[lat].count(anchor) == 1, C[lat].count(anchor)
C[lat] = C[lat].replace(anchor, anchor + SEG)
last = 128
assert C[last].startswith('    分轮记录见第 314 轮'), C[last][:30]
assert C[last].count('round-314') == 2, C[last].count('round-314')
C[last] = '    分轮记录见第 315 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-315.md">round-315</a>。'
new_c = '\n'.join(C)
assert new_c.count('round-315') == 2, new_c.count('round-315')
assert new_c.count('第 315 轮') == 1

print('map', len(m.encode()), '->', len(new_m.encode()))
print('now', len(n.encode()), '->', len(new_n.encode()))
print('index', len(c.encode()), '->', len(new_c.encode()))
print('lines', len(A), len(B), len(C))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(new_m, encoding='utf-8')
NOW.write_text(new_n, encoding='utf-8')
IDX.write_text(new_c, encoding='utf-8')
print('written')
