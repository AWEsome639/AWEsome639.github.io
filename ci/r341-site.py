import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'
FS = '\u3000'

ROW = '<tr><td>340</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-340.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 339 行、补记页到 145,099、主索引 151,737、份数句到三百零四份；站点三页一笔到 123,503 / 22,180 / 52,960，Now 四卡换 339–336、台账句到一百九十一条、十四万五千零九十九字节；四份描述型台账按逐页现量收口到十六页合计 436,577；建档 3,631；对账页表末补 R340 一行；两段表后句连着第十九轮一起推（340 与 339），差一轮的缺口照旧挂着；三处计数断言都栽在「新段自己又引了一遍」上，首页末句整行重写别丢行首四空格</td></tr>'

m = MAP.read_text()
assert len(m.encode()) == 123503, len(m.encode())
assert m.count('<tr><td>') == 351, m.count('<tr><td>')
assert m.count('落点与一句话都取自') == 2
assert m.count('表已排到第 339 行') == 1
assert m.count('表已排到第 338 行') == 1
ML = m.split('\n')
assert len(ML) == 599, len(ML)
assert ML[516].startswith('<tr><td>339</td>'), ML[516][:20]
assert len(ML[516].encode()) == 1025, len(ML[516].encode())
assert ML[517] == '    </table>'
ML.insert(517, ROW)
assert ML[518] == '    </table>'
assert sum(1 for l in ML if l.startswith('<tr><td>')) == 228
assert ML[519].count('表已排到第 339 行') == 1
assert ML[519].count('落点与一句话都取自') == 1
ML[519] = ML[519].replace('表已排到第 339 行', '表已排到第 340 行')
ML[519] = ML[519].replace('落点与一句话都取自', '第 340 行是 Round 341 补的，落点与一句话都取自')
assert ML[520].count('表已排到第 338 行') == 1
assert ML[520].count('落点与一句话都取自') == 1
ML[520] = ML[520].replace('表已排到第 338 行', '表已排到第 339 行')
ML[520] = ML[520].replace('落点与一句话都取自', '第 339 行是 Round 340 补的，落点与一句话都取自')
outm = '\n'.join(ML)
assert outm.count('<tr><td>') == 352, outm.count('<tr><td>')
assert outm.count('第 340 行是 Round 341 补的') == 1
assert outm.count('第 339 行是 Round 340 补的') == 1
assert outm.count('落点与一句话都取自') == 2
assert outm.endswith('\n')
print('map', len(m.encode()), '->', len(outm.encode()), 'row', len(ROW.encode()))

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-340.md"><b>Round 340</b>' + FS + '索引两页接上第 339 行、份数句到三百零四份（<code>2190ec8</code>）；站点三页一笔到 123,503 / 22,180 / 52,960（<code>e0cc435</code>）；四份描述型台账按现量收口到 436,577（<code>8d1e59d</code> / <code>1902287</code>）；建档 3,631（<code>af8ce2d</code>）与对账页表末一行（<code>9cf63c9</code>）；三处计数断言都栽在「新段自己又引了一遍」上，首页末句整行重写别丢行首四空格。</li>'

n = NOW.read_text()
assert len(n.encode()) == 22180, len(n.encode())
NL = n.split('\n')
assert len(NL) == 227, len(NL)
assert NL[95].count('round-339.md') == 1
for a, b in [('round-339.md', 'round-340.md'), ('三百零四份', '三百零五份'), ('一百九十条', '一百九十一条'), ('十四万五千零九十九字节', '十四万六千一百八十六字节'), ('第 339 行', '第 340 行')]:
    assert NL[95].count(a) == 1, a
    NL[95] = NL[95].replace(a, b)
assert n.count('round-339.md') == 2, n.count('round-339.md')
assert n.count('round-336.md') == 1
CS = [k for k, l in enumerate(NL) if l.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-')]
assert len(CS) == 4, CS
assert CS[0] == 106, CS[0]
NL.insert(CS[0], CARD)
CS2 = [k for k, l in enumerate(NL) if l.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-')]
assert len(CS2) == 5, CS2
drop = [k for k in CS2 if 'round-336.md' in NL[k]]
assert len(drop) == 1, drop
del NL[drop[0]]
CS3 = [k for k, l in enumerate(NL) if l.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-')]
assert len(CS3) == 4, CS3
nums = [NL[k].split('rounds/')[1][:9] for k in CS3]
assert nums == ['round-340', 'round-339', 'round-338', 'round-337'], nums
outn = '\n'.join(NL)
assert outn.count('round-340.md') == 2, outn.count('round-340.md')
assert outn.count('round-339.md') == 1, outn.count('round-339.md')
assert outn.count('round-336.md') == 0
assert outn.count('三百零五份') == 1
assert outn.endswith('\n')
print('now', len(n.encode()), '->', len(outn.encode()), 'card', len(CARD.encode()))

PARA = 'R340 六笔、两仓：索引两页接上第 339 行、到 145,099 与 151,737（<code>2190ec8</code>）；站点三页一笔到 123,503 / 22,180 / 52,960（<code>e0cc435</code>），map 补第 339 行、两段表后句一起推到 339 与 338，now 四卡换 339–336；四份描述型台账按现量口径分两支收口到 436,577（<code>8d1e59d</code> / <code>1902287</code>），建档 3,631（<code>af8ce2d</code>），另在对账页表末补 R340 一行（<code>9cf63c9</code>）。另记：三处计数断言都栽在「新段自己又引了一遍」上，首页末句整行重写别忘了行首四空格。'
LAST = '    分轮记录见第 340 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-340.md">round-340</a>。'

i = IDX.read_text()
assert len(i.encode()) == 52960, len(i.encode())
IL = i.split('\n')
assert len(IL) == 328, len(IL)
assert IL[126].startswith('    <b>Latest:</b> ')
assert IL[126].endswith('删卡后重扫 now 的列表要取第二处。'), IL[126][-24:]
assert IL[128].startswith('分轮记录见第 339 轮 '), repr(IL[128][:16])
IL[126] = IL[126] + ' ' + PARA
IL[128] = LAST
outi = '\n'.join(IL)
assert outi.count('round-339') == 0, outi.count('round-339')
assert outi.count('round-340') == 2, outi.count('round-340')
assert outi.count('R340 六笔、两仓') == 1
assert outi.endswith('\n')
print('index', len(i.encode()), '->', len(outi.encode()), 'para', len(PARA.encode()), 'last', len(LAST.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(outm)
NOW.write_text(outn)
IDX.write_text(outi)
