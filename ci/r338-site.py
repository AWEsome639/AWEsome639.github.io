import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MP = ROOT / 'map.html'
NP = ROOT / 'now.html'
IP = ROOT / 'index.html'

MROW = '<tr><td>337</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-337.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 336 行、补记页到 141,701、主索引 148,320、份数句到三百零一份；站点三页一笔到 120,283 / 22,148 / 51,088，Now 四卡换 336–333、台账句到一百八十七条、十四万一千七百零一字节；四份描述型台账按逐页现量收口到十六页合计 431,453；建档 3,679；对账页表末补 R337 一行；两段表后句连着第十六轮一起推（336 与 335），差一轮的缺口照旧挂着；第 335 行「四卡换 334–330」改回 334–331，范围的两头不再漂</td></tr>'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-337.md"><b>Round 337</b>　索引两页接上第 336 行、份数句到三百零一份（<code>40e90c5</code>）；站点三页一笔到 120,283 / 22,148 / 51,088（<code>6d45789</code>）；四份描述型台账按现量收口到 431,453（<code>098e8a7</code> / <code>1043d0f</code>）；建档 3,679（<code>304d1ab</code>）与对账页表末一行（<code>f344b15</code>）；map 第 335 行「四卡换 334–330」连着三轮漂着，这一轮改回 334–331，范围两头不再偏。</li>'

SEG = ' Round 337 六笔、两仓：索引两页接上第 336 行、到 141,701 与 148,320（<code>40e90c5</code>）；站点三页一笔到 120,283 / 22,148 / 51,088（<code>6d45789</code>），map 补第 336 行、两段表后句一起推到 336 与 335，now 四卡换 336–333；四份描述型台账按现量口径分两支收口到 431,453（<code>098e8a7</code> / <code>1043d0f</code>），建档 3,679（<code>304d1ab</code>），另在对账页表末补 R337 一行（<code>f344b15</code>）。另记：换数成篇只换大号、小号原地不动，范围的两头便会一路偏着；新行里的范围从此手写、不进替换。'

m = MP.read_text()
assert len(m.encode()) == 120283, len(m.encode())
assert m.count('<tr><td>') == 348
ML = m.split('\n')
assert sum(1 for l in ML if l.startswith('<tr><td>')) == 224
t = [x for x, l in enumerate(ML) if l.startswith('<tr><td>336</td>')]
assert len(t) == 1, t
ti = t[0]
assert ML[ti + 1] == '    </table>'
ML.insert(ti + 1, MROW)
p = [x for x, l in enumerate(ML) if l.startswith('    <p style="margin-top:14px">表已排到第 336 行，')]
assert len(p) == 1, p
q = [x for x, l in enumerate(ML) if l.startswith('    <p style="margin-top:14px">表已排到第 335 行，')]
assert len(q) == 1, q
ML[p[0]] = ML[p[0]].replace('表已排到第 336 行，', '表已排到第 337 行，', 1)
assert ML[p[0]].count('落点与一句话都取自') == 1
ML[p[0]] = ML[p[0]].replace('落点与一句话都取自', '第 337 行是 Round 338 补的，落点与一句话都取自', 1)
ML[q[0]] = ML[q[0]].replace('表已排到第 335 行，', '表已排到第 336 行，', 1)
assert ML[q[0]].count('落点与一句话都取自') == 1
ML[q[0]] = ML[q[0]].replace('落点与一句话都取自', '第 336 行是 Round 337 补的，落点与一句话都取自', 1)
mout = '\n'.join(ML)
assert mout.count('<tr><td>') == 349
assert mout.count('第 337 行是 Round 338 补的') == 1
assert mout.count('表已排到第 337 行') == 1

n = NP.read_text()
assert len(n.encode()) == 22148, len(n.encode())
NL = n.split('\n')
assert NL[95].count('round-336.md') == 1
NL[95] = (NL[95].replace('round-336.md', 'round-337.md')
                .replace('三百零一份', '三百零二份')
                .replace('一百八十七条', '一百八十八条')
                .replace('十四万一千七百零一字节', '十四万二千八百二十四字节')
                .replace('第 336 行', '第 337 行'))
u = [x for x, l in enumerate(NL) if l.strip() == '<ul class="now">']
assert len(u) == 3, u
u0 = [x for x in u if NL[x + 1].startswith('<li><a class="round"')]
assert len(u0) == 1, u0
u0 = u0[0]
NL.insert(u0 + 1, CARD)
d = [x for x, l in enumerate(NL) if l.startswith('<li><a class="round"') and 'rounds/round-333.md' in l]
assert len(d) == 1, d
del NL[d[0]]
cards = [l for l in NL if l.startswith('<li><a class="round"')]
assert len(cards) == 4, len(cards)
assert [c.split('rounds/')[1][:9] for c in cards] == ['round-337', 'round-336', 'round-335', 'round-334']
nout = '\n'.join(NL)
assert nout.count('round-333.md') == 0

il = IP.read_text()
assert len(il.encode()) == 51088, len(il.encode())
IL = il.split('\n')
assert IL[126].startswith('    <b>Latest:</b> ')
assert IL[126].endswith('这一轮改回 334–331。')
IL[126] = IL[126] + SEG
assert IL[128].count('第 336 轮') == 1 and IL[128].count('round-336') == 2
IL[128] = IL[128].replace('第 336 轮', '第 337 轮').replace('round-336', 'round-337')
iout = '\n'.join(IL)
assert iout.count('round-336') == 0
assert iout.count('round-337') == 2

print('map', len(m.encode()), '->', len(mout.encode()), 'row', len(MROW.encode()))
print('now', len(n.encode()), '->', len(nout.encode()), 'card', len(CARD.encode()))
print('index', len(il.encode()), '->', len(iout.encode()), 'seg', len(SEG.encode()))
print('sum', len(mout.encode()) + len(nout.encode()) + len(iout.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MP.write_text(mout)
NP.write_text(nout)
IP.write_text(iout)
