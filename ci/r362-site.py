# R362 site: map row 360, now cards, index Latest.
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

ROW360 = ('<tr><td>360</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
          '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
          '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
          '<code>docs/rounds/round-360.md</code>、<code>docs/rounds/publishing-channel.md</code>、'
          '<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、<code>map.html</code>、'
          '<code>now.html</code>、<code>index.html</code></td><td>'
          '索引两页接上第 359 行、补记页到 169,656、主索引到 176,277、'
          '份数句到三百二十四份；站点三页一笔到 145,458 / 21,809 / 65,925，'
          'Now 四卡换 359–356、台账句到二百一十条、十六万九千六百五十六字节；'
          '四份描述型台账按逐页现量收口到十六页合计 471,126；'
          '建档 4,175，另推一页 <code>docs/rounds/publishing-channel.md</code> 2,391；'
          '对账页表体补 R360 一行；两段表后句连着第三十八轮一起推（359 与 358）；'
          '这一轮四笔数据被 runner 的 paths 写错压了整轮、一个都没跑，'
          'R361 改回触发文件自身路径后七十五秒内全部落地</td></tr>')

CARD360 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-360.md">'
           '<b>Round 360</b>　索引两页接上第 359 行、份数句到三百二十四份'
           '（<code>f7a64c1</code>）；站点三页一笔到 145,458 / 21,809 / 65,925（<code>6a3eaaf</code>）；'
           '四份描述型台账按现量收口到 471,126（<code>794aff6</code> / <code>68ef9e1</code>）；'
           '建档 4,175（<code>08fb9fc</code>）与一页 <code>publishing-channel.md</code> 2,391（<code>acf1b14</code>）。'
           '这一轮被 runner 的 paths 写错压了整轮，R361 改回后七十五秒内全部落地。</li>')

SEG360 = (' Round 360 六笔数据被 runner 的 paths 写错压了整轮：'
          '索引两页到 171,103 / 176,712（<code>f7a64c1</code>）、'
          '站点三页到 145,458 / 21,809 / 65,925（<code>6a3eaaf</code>）、'
          '四份台账到 471,126（<code>794aff6</code> / <code>68ef9e1</code>）；'
          'R361 将 paths 改回触发文件自身路径、七十五秒内全部落地。')

OLD_LEDGER = '现写到 <code>round-359.md</code>（R36 起共三百二十四份）'
NEW_LEDGER = '现写到 <code>round-361.md</code>（R36 起共三百二十六份）'
OLD_MIRROR = '（二百一十条、十六万九千六百五十六字节，已排到第 359 行）'
NEW_MIRROR = '（二百零八条、十七万一千一百零三字节，已排到第 360 行）'

# ---------------- map ----------------
T = MAP.read_text()
m0 = len(T.encode())
L = T.split('\n')
assert L[536].startswith('<tr><td>359</td>'), L[536][:24]
assert L[537].strip() == '</table>', repr(L[537][:20])
assert L[538].lstrip().startswith('<p style="margin-top:14px">表已排到第 359 行'), L[538][:60]
assert L[539].lstrip().startswith('<p style="margin-top:14px">表已排到第 358 行'), L[539][:60]
assert T.count('<tr><td>360</td>') == 0
A = '表已排到第 359 行'
c1 = L[538].count('第 359 行是 Round 360 补的，落点')
c2 = L[539].count('第 358 行是 Round 359 补的，落点')
assert c1 == 1, c1
assert c2 == 1, c2
L[538] = L[538].replace(A, '表已排到第 360 行').replace(
    '第 359 行是 Round 360 补的，落点',
    '第 359 行是 Round 360 补的，第 360 行是 Round 362 补的，落点')
L[539] = L[539].replace('表已排到第 358 行', '表已排到第 359 行').replace(
    '第 358 行是 Round 359 补的，落点',
    '第 358 行是 Round 359 补的，第 359 行是 Round 360 补的，落点')
L.insert(537, ROW360)
M = '\n'.join(L)
assert M.count('<tr><td>360</td>') == 1, M.count('<tr><td>360</td>')
assert M.count('表已排到第 360 行') == 1
assert M.count('表已排到第 359 行') == 1
MAP.write_text(M)

# ---------------- now ----------------
N0 = NOW.read_text()
n0 = len(N0.encode())
N = N0.split('\n')
assert N0.count(OLD_LEDGER) == 1, N0.count(OLD_LEDGER)
assert N0.count(OLD_MIRROR) == 1, N0.count(OLD_MIRROR)
line = N[95]
assert line.count(OLD_LEDGER) == 1 and line.count(OLD_MIRROR) == 1
N[95] = line.replace(OLD_LEDGER, NEW_LEDGER).replace(OLD_MIRROR, NEW_MIRROR)
first = [i for i, x in enumerate(N) if x.startswith('<li><a class="round" href=')]
assert len(first) == 4, len(first)
assert N[first[0]].count('round-359.md') == 1
N.insert(first[0], CARD360)
drop = [i for i, x in enumerate(N) if 'round-356.md' in x]
assert len(drop) == 1, drop
assert N[drop[0]].startswith('<li><a class="round" href=')
del N[drop[0]]
N2 = '\n'.join(N)
assert N2.count('round-360.md') == 1, N2.count('round-360.md')
assert N2.count('round-356.md') == 0
cards = [x for x in N if x.startswith('<li><a class="round" href=')]
assert len(cards) == 4, len(cards)
order = [c.split('round-')[1][:3] for c in cards]
assert order == ['360', '359', '358', '357'], order
NOW.write_text(N2)

# ---------------- index ----------------
I0 = IDX.read_text()
i0 = len(I0.encode())
I = I0.split('\n')
assert 'Latest' in I[126], I[126][:20]
assert I[126].rstrip().endswith('尾行留档。'), I[126][-20:]
assert I0.count('Round 360 六笔数据') == 0
I[126] = I[126].rstrip() + SEG360
I2 = '\n'.join(I)
assert I2.count('Round 360 六笔数据') == 1
IDX.write_text(I2)

print('map   %d -> %d (+%d)' % (m0, len(M.encode()), len(M.encode()) - m0))
print('now   %d -> %d (%+d)' % (n0, len(N2.encode()), len(N2.encode()) - n0))
print('index %d -> %d (+%d)' % (i0, len(I2.encode()), len(I2.encode()) - i0))
print('row %d  card %d  seg %d' % (len(ROW360.encode()), len(CARD360.encode()), len(SEG360.encode())))
if os.environ.get('DRY'):
    sys.exit(0)
