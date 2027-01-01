import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'
FS = '\u3000'

ROW = '<tr><td>339</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-339.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 338 行、补记页到 143,918、主索引 150,547、份数句到三百零三份；站点三页一笔到 122,409 / 22,202 / 52,334，Now 四卡换 338–335、台账句到一百九十条、十四万五千零九十九字节；四份描述型台账按逐页现量收口到十六页合计 434,879；建档 3,501；对账页表末补 R339 一行；两段表后句连着第十八轮一起推（338 与 337），差一轮的缺口照旧挂着；上一轮的尾句只当线索，别留「某份档案不在某页」的断言，删卡后重扫列表要取第二处</td></tr>'

m = MAP.read_text()
assert len(m.encode()) == 122409, len(m.encode())
assert m.count('<tr><td>') == 350, m.count('<tr><td>')
assert m.count('表已排到') == 2
assert m.count('落点与一句话都取自') == 2
assert m.count('表已排到第 338 行') == 1
assert m.count('表已排到第 337 行') == 1
ML = m.split('\n')
assert len(ML) == 597, len(ML)
assert ML[515].startswith('<tr><td>338</td>'), ML[515][:20]
assert len(ML[515].encode()) == 998, len(ML[515].encode())
assert ML[516] == '    </table>'
ML.insert(516, ROW)
assert ML[517] == '    </table>'
assert sum(1 for l in ML if l.startswith('<tr><td>')) == 227
assert ML[518].count('表已排到第 338 行') == 1
assert ML[518].count('落点与一句话都取自') == 1
ML[518] = ML[518].replace('表已排到第 338 行', '表已排到第 339 行')
ML[518] = ML[518].replace('落点与一句话都取自', '第 339 行是 Round 340 补的，落点与一句话都取自')
assert ML[519].count('表已排到第 337 行') == 1
assert ML[519].count('落点与一句话都取自') == 1
ML[519] = ML[519].replace('表已排到第 337 行', '表已排到第 338 行')
ML[519] = ML[519].replace('落点与一句话都取自', '第 338 行是 Round 339 补的，落点与一句话都取自')
outm = '\n'.join(ML)
assert outm.count('<tr><td>') == 351, outm.count('<tr><td>')
assert outm.count('第 339 行是 Round 340 补的') == 1
assert outm.count('第 338 行是 Round 339 补的') == 2
assert outm.count('落点与一句话都取自') == 2
assert outm.endswith('\n')
print('map', len(m.encode()), '->', len(outm.encode()), 'row', len(ROW.encode()))

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-339.md"><b>Round 339</b>' + FS + '索引两页接上第 338 行、份数句到三百零三份（<code>4212ede</code>）；站点三页一笔到 122,409 / 22,202 / 52,334（<code>c168b22</code>）；四份描述型台账按现量收口到 434,879（<code>bd6f0b9</code> / <code>4623de0</code>）；建档 3,501（<code>734c6c6</code>）与对账页表末一行（<code>a42384f</code>）；上一轮的尾句只当线索，删卡后重扫列表要取第二处。</li>'

n = NOW.read_text()
assert len(n.encode()) == 22202, len(n.encode())
NL = n.split('\n')
assert len(NL) == 227, len(NL)
assert NL[95].count('round-338.md') == 1
for a, b in [('round-338.md', 'round-339.md'), ('三百零三份', '三百零四份'), ('一百八十九条', '一百九十条'), ('十四万三千九百一十八字节', '十四万五千零九十九字节'), ('第 338 行', '第 339 行')]:
    assert NL[95].count(a) == 1, a
    NL[95] = NL[95].replace(a, b)
assert n.count('round-338.md') == 2, n.count('round-338.md')
assert n.count('round-335.md') == 1
CS = [k for k, l in enumerate(NL) if l.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-')]
assert len(CS) == 4, CS
assert CS[0] == 106, CS[0]
NL.insert(CS[0], CARD)
CS2 = [k for k, l in enumerate(NL) if l.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-')]
assert len(CS2) == 5, CS2
drop = [k for k in CS2 if 'round-335.md' in NL[k]]
assert len(drop) == 1, drop
del NL[drop[0]]
CS3 = [k for k, l in enumerate(NL) if l.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-')]
assert len(CS3) == 4, CS3
nums = [NL[k].split('rounds/')[1][:9] for k in CS3]
assert nums == ['round-339', 'round-338', 'round-337', 'round-336'], nums
outn = '\n'.join(NL)
assert outn.count('round-339.md') == 2, outn.count('round-339.md')
assert outn.count('round-338.md') == 1, outn.count('round-338.md')
assert outn.count('round-335.md') == 0
assert outn.count('三百零四份') == 1
assert outn.endswith('\n')
print('now', len(n.encode()), '->', len(outn.encode()), 'card', len(CARD.encode()))

PARA = 'R339 六笔、两仓：索引两页接上第 338 行、到 143,918 与 150,547（<code>4212ede</code>）；站点三页一笔到 122,409 / 22,202 / 52,334（<code>c168b22</code>），map 补第 338 行、两段表后句一起推到 338 与 337，now 四卡换 338–335；四份描述型台账按现量口径分两支收口到 434,879（<code>bd6f0b9</code> / <code>4623de0</code>），建档 3,501（<code>734c6c6</code>），另在对账页表末补 R339 一行（<code>a42384f</code>）。另记：上一轮的尾句只当线索，别写「某份档案不在某页」的断言，删卡后重扫 now 的列表要取第二处。'
LAST = '分轮记录见第 339 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-339.md">round-339</a>。'

i = IDX.read_text()
assert len(i.encode()) == 52334, len(i.encode())
IL = i.split('\n')
assert len(IL) == 328, len(IL)
assert IL[126].startswith('    <b>Latest:</b> ')
assert IL[126].endswith('换数成篇的段落里短号最容易漏换。'), IL[126][-30:]
assert IL[128].startswith('    分轮记录见第 338 轮 ')
IL[126] = IL[126] + ' ' + PARA
IL[128] = LAST
outi = '\n'.join(IL)
assert outi.count('round-338') == 0, outi.count('round-338')
assert outi.count('round-339') == 2, outi.count('round-339')
assert outi.count('R339 六笔、两仓') == 1
assert outi.endswith('\n')
print('index', len(i.encode()), '->', len(outi.encode()), 'para', len(PARA.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(outm)
NOW.write_text(outn)
IDX.write_text(outi)
