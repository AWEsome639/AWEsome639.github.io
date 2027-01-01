#!/usr/bin/env python3
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SB = '\u3000'

# ---------------- map.html ----------------
mp = ROOT / 'map.html'
m = mp.read_text(encoding='utf-8')
assert m.count('<table') == 4 and m.count('</table>') == 3
assert m.count('<tr><td>318</td>') == 0
L = m.split('\n')
idx = [i for i, l in enumerate(L) if l.startswith('<tr><td>317</td>')]
assert len(idx) == 1, idx
j = idx[0]
assert L[j + 1].lstrip().startswith('<p style="margin-top:14px">表已排到第 317 行'), repr(L[j + 1][:60])

ROW318 = (
    '<tr><td>318</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
    '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-318.md</code>、<code>docs/ci/</code>、'
    '<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>'
    '索引两页接上第 317 行、补记页到 115,439、主索引 125,895、份数句到二百八十二份；'
    '站点三页一笔到 101,779 / 21,860 / 38,705，Now 四卡换 314–317、台账句到一百六十八条、十一万五千四百三十九字节；'
    '四份描述型台账分两支收口到十六页合计 400,278；建档 3,094；这一轮补齐主索引里被截断的第 316 行，'
    '长表当锚替换只写进前半句，往后续行前先把上一行读全</td></tr>'
)
assert '\n' not in ROW318
L.insert(j + 1, ROW318)
L.insert(j + 2, '    </table>')

pA = [i for i, l in enumerate(L) if l.lstrip().startswith('<p style="margin-top:14px">表已排到第 317 行')]
pB = [i for i, l in enumerate(L) if l.lstrip().startswith('<p style="margin-top:14px">表已排到第 316 行')]
assert len(pA) == 1 and len(pB) == 1, (pA, pB)
a, b = pA[0], pB[0]
assert L[a].count('表已排到第 317 行') == 1
assert L[b].count('表已排到第 316 行') == 1
assert L[a].count('第 317 行是 Round 318 补的，落点') == 1
assert L[b].count('第 316 行是 Round 317 补的，落点') == 1
L[a] = L[a].replace('表已排到第 317 行', '表已排到第 318 行')
L[a] = L[a].replace('第 317 行是 Round 318 补的，落点', '第 317 行是 Round 318 补的，第 318 行是 Round 319 补的，落点')
L[b] = L[b].replace('表已排到第 316 行', '表已排到第 317 行')
L[b] = L[b].replace('第 316 行是 Round 317 补的，落点', '第 316 行是 Round 317 补的，第 317 行是 Round 318 补的，落点')
new_m = '\n'.join(L)
assert new_m.count('</table>') == 4
assert new_m.count('表已排到第 318 行') == 1
assert new_m.count('表已排到第 317 行') == 1
assert new_m.count('<tr><td>318</td>') == 1

# ---------------- now.html ----------------
np_ = ROOT / 'now.html'
n = np_.read_text(encoding='utf-8')
N = n.split('\n')
assert N[95].count('round-317.md') == 1, N[95][:80]
assert N[95].count('共二百八十二份') == 1
assert N[95].count('一百六十八条、十一万五千四百三十九字节，已排到第 317 行') == 1
N[95] = (N[95]
         .replace('round-317.md', 'round-318.md')
         .replace('共二百八十二份', '共二百八十三份')
         .replace('一百六十八条、十一万五千四百三十九字节，已排到第 317 行',
                  '一百六十九条、十一万六千九百五十三字节，已排到第 318 行'))
cards = [i for i, l in enumerate(N) if l.startswith('<li><a class="round" href=')]
assert len(cards) == 4, cards
assert N[cards[0]].count('round-317.md') == 1
assert n.count('round-314.md') == 1, n.count('round-314.md')

CARD = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-318.md">'
    '<b>Round 318</b>' + SB + '索引两页接上第 317 行、份数句到二百八十二份（<code>eb5ef52</code>）；'
    '站点三页到 101,779 / 21,860 / 38,705（<code>12652b0</code>）；四份描述型台账到 400,278'
    '（<code>b78b21c</code> / <code>c7283c1</code>）；建档 3,094（<code>9aecfa9</code>）；'
    '顺带补齐主索引里被截断的第 316 行。</li>'
)
assert '\n' not in CARD
N.insert(cards[0], CARD)
N = [l for l in N if 'round-314.md' not in l]
new_n = '\n'.join(N)
assert new_n.count('<li><a class="round" href=') == 4
assert new_n.count('round-314.md') == 0
assert new_n.count('round-318.md') == 2  # 台账句 + 卡片

# ---------------- index.html ----------------
xp = ROOT / 'index.html'
x = xp.read_text(encoding='utf-8')
X = x.split('\n')
assert X[126].startswith('    <b>Latest:</b> ')
assert X[126].endswith('另记：缩进与处数都别用眼睛数。'), repr(X[126][-40:])
assert X[128].count('317') == 3, X[128].count('317')
ADD = (
    ' Round 318 五笔数据全中，另加一处修补：索引两页到 115,439 / 125,895（<code>eb5ef52</code>）；'
    '站点三页一笔到 101,779 / 21,860 / 38,705（<code>12652b0</code>），map 这一轮长了两千七百多字节、'
    'now 连着三轮往短里走；四份描述型台账分两支收口到 400,278（<code>b78b21c</code> / <code>c7283c1</code>），'
    '建档 3,094（<code>9aecfa9</code>）。另记：主索引第 316 行只写了前半句、没有 <code>|</code> 收尾，是这一轮才补上的；'
    '续行之前先把上一行读全。'
)
X[126] = X[126] + ADD
X[128] = X[128].replace('317', '318')
new_x = '\n'.join(X)
assert new_x.count('round-318.md') == 1
assert new_x.count('round-317.md') == 0

print('map', len(m.encode()), '->', len(new_m.encode()))
print('now', len(n.encode()), '->', len(new_n.encode()))
print('index', len(x.encode()), '->', len(new_x.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

mp.write_text(new_m, encoding='utf-8')
np_.write_text(new_n, encoding='utf-8')
xp.write_text(new_x, encoding='utf-8')
print('written')
