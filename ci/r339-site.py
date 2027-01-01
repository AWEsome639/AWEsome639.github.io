import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
M = ROOT / 'map.html'
W = ROOT / 'now.html'
I = ROOT / 'index.html'

ROW = '<tr><td>338</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-338.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 337 行、补记页到 142,824、主索引 149,433、份数句到三百零二份；站点三页一笔到 121,342 / 22,185 / 51,727，Now 四卡换 337–334、台账句到一百八十八条、十四万二千八百二十四字节；四份描述型台账按逐页现量收口到十六页合计 433,188；建档 3,705；对账页表末补 R338 一行；两段表后句连着第十七轮一起推（337 与 336），差一轮的缺口照旧挂着；断言「全页只一枚」先解量，换数成篇的段落里短号最容易漏换</td></tr>'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-338.md"><b>Round 338</b>\u3000索引两页接上第 337 行、份数句到三百零二份（<code>51ca814</code>）；站点三页一笔到 121,342 / 22,185 / 51,727（<code>67e1a14</code>）；四份描述型台账按现量收口到 433,188（<code>df986e8</code> / <code>426a7b8</code>）；建档 3,705（<code>4c09034</code>）与对账页表末一行（<code>99c6460</code>）；断言「全页只一枚」先解量，换数成篇的段落里短号最容易漏换。</li>'

SEG = ' R338 六笔、两仓：索引两页接上第 337 行、到 142,824 与 149,433（<code>51ca814</code>）；站点三页一笔到 121,342 / 22,185 / 51,727（<code>67e1a14</code>），map 补第 337 行、两段表后句一起推到 337 与 336，now 四卡换 337–334；四份描述型台账按现量口径分两支收口到 433,188（<code>df986e8</code> / <code>426a7b8</code>），建档 3,705（<code>4c09034</code>），另在对账页表末补 R338 一行（<code>99c6460</code>）。另记：断言「全页只一枚」之前先把旧值数一遍；换数成篇的段落里短号最容易漏换。'

s = M.read_text()
assert len(s.encode()) == 121342, len(s.encode())
ML = s.split('\n')
assert sum(1 for l in ML if l.startswith('<tr><td>')) == 225
assert s.count('<tr><td>') == 349
j = [k for k, l in enumerate(ML) if l.startswith('<tr><td>337</td>')]
assert len(j) == 1, j
r = j[0]
assert ML[r + 1] == '    </table>', repr(ML[r + 1][:20])
ML.insert(r + 1, ROW)

k = [k2 for k2, l in enumerate(ML) if l.startswith('    <p style="margin-top:14px">表已排到第 337 行')]
assert len(k) == 1, k
k2 = k[0]
assert ML[k2].count('落点与一句话都取自') == 1
ML[k2] = ML[k2].replace('表已排到第 337 行', '表已排到第 338 行', 1).replace('第 337 行是 Round 338 补的，', '第 337 行是 Round 338 补的，第 338 行是 Round 339 补的，', 1)

g = [k3 for k3, l in enumerate(ML) if l.startswith('    <p style="margin-top:14px">表已排到第 336 行')]
assert len(g) == 1, g
g2 = g[0]
assert ML[g2].count('落点与一句话都取自') == 1
ML[g2] = ML[g2].replace('表已排到第 336 行', '表已排到第 337 行', 1).replace('第 336 行是 Round 337 补的，', '第 336 行是 Round 337 补的，第 337 行是 Round 338 补的，', 1)

outM = '\n'.join(ML)
assert sum(1 for l in ML if l.startswith('<tr><td>')) == 226
assert outM.count('<tr><td>') == 350
assert outM.count('| 338 |') == 0
assert outM.count('第 338 行是 Round 339 补的，') == 1
assert outM.count('第 337 行是 Round 338 补的，') == 2, outM.count('第 337 行是 Round 338 补的，')
assert outM.endswith('\n')

w = W.read_text()
assert len(w.encode()) == 22185, len(w.encode())
WL = w.split('\n')
assert sum(1 for l in WL if l.strip() == '<ul class="now">') == 3
li = [k4 for k4, l in enumerate(WL) if l.startswith('      <li><b>台账</b><span>')]
assert len(li) == 1, li
LZ = li[0]
assert 'round-337.md' in WL[LZ] and '三百零二份' in WL[LZ]
WL[LZ] = WL[LZ].replace('round-337.md', 'round-338.md').replace('三百零二份', '三百零三份').replace('一百八十八条', '一百八十九条').replace('十四万二千八百二十四字节', '十四万三千九百一十八字节').replace('第 337 行', '第 338 行')
assert 'round-338.md' in WL[LZ] and '第 338 行' in WL[LZ]

ck = [k5 for k5, l in enumerate(WL) if l.strip() == '<ul class="now">']
c = ck[1]
assert WL[c + 1].startswith('<li><a class="round" href='), repr(WL[c + 1][:40])
WL.insert(c + 1, CARD)
drop = [k6 for k6, l in enumerate(WL) if 'rounds/round-334.md' in l]
assert len(drop) == 1, drop
assert drop[0] > c + 1
assert 'rounds/round-334.md' not in outM
nWL = WL[:drop[0]] + WL[drop[0] + 1:]
assert len(nWL) == len(WL) - 1
c2 = [k7 for k7, l in enumerate(nWL) if l.strip() == '<ul class="now">']
cs = c2[0]
cards = [k8 for k8 in range(cs + 1, cs + 12) if nWL[k8].startswith('<li><a class="round" href=')]
assert len(cards) == 4, cards
seq = [nWL[k9].split('rounds/')[1][:9] for k9 in cards]
assert seq == ['round-338', 'round-337', 'round-336', 'round-335'], seq
assert 'rounds/round-334.md' not in '\n'.join(nWL)
outW = '\n'.join(nWL)
assert outW.endswith('\n')

i = I.read_text()
assert len(i.encode()) == 51727, len(i.encode())
IL = i.split('\n')
assert len(IL) == 328, len(IL)
lt = [k10 for k10, l in enumerate(IL) if l.lstrip().startswith('<b>Latest:</b> ')]
assert len(lt) == 1, lt
LT = lt[0]
assert IL[LT].endswith('新行里的范围从此手写、不进替换。'), repr(IL[LT][-30:])
IL[LT] = IL[LT] + SEG
fn = [k11 for k11, l in enumerate(IL) if l.lstrip().startswith('分轮记录见第 337 轮')]
assert len(fn) == 1, fn
F = fn[0]
assert IL[F].count('round-337') == 2, IL[F].count('round-337')
IL[F] = IL[F].replace('第 337 轮', '第 338 轮').replace('round-337.md', 'round-338.md').replace('>round-337<', '>round-338<')
assert 'round-337' not in IL[F]
assert IL[F].count('round-338') == 2
outI = '\n'.join(IL)
assert outI.count('round-337') == 0, outI.count('round-337')
assert outI.count('round-338') == 2
assert sum(1 for l in IL if 'Last updated January 2027' in l) >= 1
assert outI.endswith('\n')

print('map.html', len(s.encode()), '->', len(outM.encode()), 'row', len(ROW.encode()))
print('now.html', len(w.encode()), '->', len(outW.encode()), 'card', len(CARD.encode()))
print('index.html', len(i.encode()), '->', len(outI.encode()), 'seg', len(SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

M.write_text(outM)
W.write_text(outW)
I.write_text(outI)
