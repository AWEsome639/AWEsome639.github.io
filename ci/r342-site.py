import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
INDEX = ROOT / 'index.html'

ROW = '<tr><td>341</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-341.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 340 行、补记页到 146,186、主索引 152,877、份数句到三百零五份；站点三页一笔到 124,594 / 22,185 / 53,583，Now 四卡换 340–337、台账句到一百九十一条、十四万六千一百八十六字节；四份描述型台账按逐页现量收口到十六页合计 438,296；建档 3,630；对账页表末补 R341 一行；两段表后句连着第二十轮一起推（341 与 340），差一轮的缺口照旧挂着；「第 N 行是 Round M 补的」这句同时住在两段，断言只数一处必红</td></tr>'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-341.md"><b>Round 341</b>\u3000索引两页接上第 340 行、份数句到三百零五份（<code>97274d7</code>）；站点三页一笔到 124,594 / 22,185 / 53,583（<code>e56fc3f</code>）；四份描述型台账按现量收口到 438,296（<code>657998f</code> / <code>23d193e</code>）；建档 3,630（<code>17d5be1</code>）与对账页表末一行（<code>813da5e</code>）；map 表后那句上一轮已续过一句，本轮再续必成两枚。</li>'

LATEST = ' R341 六笔、两仓：索引两页接上第 340 行、到 146,186 与 152,877（<code>97274d7</code>）；站点三页一笔到 124,594 / 22,185 / 53,583（<code>e56fc3f</code>），map 补第 340 行、两段表后句一起推到 340 与 339，now 四卡换 340–337；四份描述型台账按现量口径分两支收口到 438,296（<code>657998f</code> / <code>23d193e</code>），建档 3,630（<code>17d5be1</code>），另在对账页表末补 R341 一行（<code>813da5e</code>）。另记：map 表后那句上一轮已续过一句、本轮再续必成两枚，落笔前先现量。'

# ---- map.html
s = MAP.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 124594, len(s.encode())
L = s.split('\n')
assert len(L) == 599, len(L)
assert s.count('<tr><td>') == 352
assert sum(1 for l in L if l.startswith('<tr><td>')) == 228
assert s.count('表已排到第 340 行') == 1
assert s.count('表已排到第 339 行') == 1
assert s.count('第 340 行是 Round 341 补的，') == 1
assert s.count('第 339 行是 Round 340 补的，') == 2
j = [k for k, l in enumerate(L) if l.startswith('<tr><td>340</td>')]
assert len(j) == 1, j
assert L[j[0] + 1] == '    </table>', repr(L[j[0] + 1])
L.insert(j[0] + 1, ROW)
ps = [k for k, l in enumerate(L) if l.startswith('    <p style="margin-top:14px">') and '表已排到第' in l]
assert len(ps) == 2, ps
a, b = ps[0], ps[1]
pa, pb = L[a], L[b]
assert pa.count('第 340 行是 Round 341 补的，') == 1
assert pa.count('表已排到第 340 行') == 1
pa = pa.replace('表已排到第 340 行', '表已排到第 341 行')
pa = pa.replace('第 340 行是 Round 341 补的，', '第 340 行是 Round 341 补的，第 341 行是 Round 342 补的，')
assert pb.count('第 339 行是 Round 340 补的，') == 1
assert pb.count('表已排到第 339 行') == 1
pb = pb.replace('表已排到第 339 行', '表已排到第 340 行')
pb = pb.replace('第 339 行是 Round 340 补的，', '第 339 行是 Round 340 补的，第 340 行是 Round 341 补的，')
L[a], L[b] = pa, pb
out = '\n'.join(L)
assert out.count('<tr><td>') == 353
assert out.count('表已排到第 341 行') == 1 and out.count('表已排到第 340 行') == 1
assert out.count('第 341 行是 Round 342 补的') == 1
assert out.count('第 340 行是 Round 341 补的') == 2
assert out.count('第 339 行是 Round 340 补的') == 2
assert len(out.split('\n')) == 600
print('map.html', 124594, '->', len(out.encode()), 'row', len(ROW.encode()))

# ---- now.html
n = NOW.read_text()
assert n.endswith('\n')
assert len(n.encode()) == 22185, len(n.encode())
N = n.split('\n')
assert len(N) == 227, len(N)
c2 = [k for k, l in enumerate(N) if l.strip() == '<ul class="now">']
assert len(c2) == 3, c2
assert N[95].count('round-340.md') == 1
for a, b in [('round-340.md', 'round-341.md'), ('三百零五份', '三百零六份'), ('一百九十一条', '一百九十二条'), ('十四万六千一百八十六字节', '十四万七千二百八十字节'), ('第 340 行', '第 341 行')]:
    assert N[95].count(a) == 1, a
    N[95] = N[95].replace(a, b)
N.insert(c2[1] + 1, CARD)
delk = [k for k, l in enumerate(N) if 'rounds/round-337.md"' in l]
assert len(delk) == 1, delk
del N[delk[0]]
cards = [k for k, l in enumerate(N) if l.startswith('<li><a class="round"')]
assert len(cards) == 4, len(cards)
order = [N[k].split('rounds/')[1][:9] for k in cards]
assert order == ['round-341', 'round-340', 'round-339', 'round-338'], order
outn = '\n'.join(N)
print('now.html', 22185, '->', len(outn.encode()), 'card', len(CARD.encode()))

# ---- index.html
t = INDEX.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 53583, len(t.encode())
T = t.split('\n')
assert len(T) == 328, len(T)
assert T[126].startswith('    <b>Latest:</b> ')
assert T[126].endswith('别忘了行首四空格。'), T[126][-30:]
assert T[128] == '    分轮记录见第 340 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-340.md">round-340</a>。', repr(T[128])
T[126] = T[126] + LATEST
T[128] = T[128].replace('第 340 轮', '第 341 轮').replace('round-340.md', 'round-341.md').replace('>round-340<', '>round-341<')
outt = '\n'.join(T)
assert outt.count('round-341.md') == 1
assert outt.count('>round-341</a>') == 1
assert outt.count('round-340') == 0
assert outt.count('round-341') == 2, outt.count('round-341')
assert len(T[128].encode()) == 133, len(T[128].encode())
print('index.html', 53583, '->', len(outt.encode()), 'latest', len(LATEST.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(out)
NOW.write_text(outn)
INDEX.write_text(outt)
