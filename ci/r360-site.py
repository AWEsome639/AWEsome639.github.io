import os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'
W = '\u3000'
ROW359 = ('<tr><td>359</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
          '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
          '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-359.md</code>、<code>docs/rounds/sums-audit.md</code>、'
          '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
          '<td>索引两页接上第 358 行、补记页到 168,386、主索引到 175,021、份数句到三百二十三份；'
          '站点三页一笔到 144,296 / 21,809 / 65,134，Now 四卡换 358–355、台账句到二百零九条、十六万八千三百八十六字节；'
          '四份描述型台账按逐页现量收口到十六页合计 469,173；建档 5,161；对账页表体补 R358 与 R359 两行；'
          '两段表后句连着第三十七轮一起推（358 与 357）；'
          '这一轮三处坑都在通道与位置上：两支载荷内联时各漏抄三行注释、<code>cmp</code> 差而行为等价，'
          '对账页上一轮行被追加到文件尾、表体在 R357 处断格</td></tr>')
CARD359 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-359.md">'
           '<b>Round 359</b>' + W + '索引两页接上第 358 行、份数句到三百二十三份（<code>d2554d7</code>）；'
           '站点三页一笔到 144,296 / 21,809 / 65,134（<code>14c94df</code>）；'
           '四份描述型台账按现量收口到 469,173（<code>94c0a1e</code> / <code>2638364</code>）；'
           '建档 5,161（<code>98fec44</code>）与对账页表体两行（<code>8086857</code>）。</li>')
SEG359 = (' Round 359 六笔数据、两仓：索引两页接上第 358 行、到 168,386 与 175,021（<code>d2554d7</code>）；'
          '站点三页一笔到 144,296 / 21,809 / 65,134（<code>14c94df</code>），map 补第 358 行、两段表后句一起推到 358 与 357；'
          '四份描述型台账按现量口径分两支收口到 469,173（<code>94c0a1e</code> / <code>2638364</code>），'
          '建档 5,161（<code>137c50d</code> 经 <code>98fec44</code> 修正），另在对账页表体补 R358 与 R359 两行（<code>8086857</code>）。'
          '另记：这一轮三处坑都在通道与位置上——两支载荷内联时各漏抄三行注释、<code>cmp</code> 差而行为等价；'
          '对账页上一轮行被 <code>rstrip</code> 追加到文件尾、表体在 R357 处断格，改在表体插两行、尾行留档。')
s = MAP.read_text()
b0 = len(s.encode())
L = s.split('\n')
ti = [i for i, l in enumerate(L) if l.startswith('<tr><td>358</td>')]
assert len(ti) == 1, ti
ti = ti[0]
assert L[ti + 1] == '    </table>', repr(L[ti + 1])
L.insert(ti + 1, ROW359)
i1 = [i for i, l in enumerate(L) if l.startswith('    <p style="margin-top:14px">表已排到第 358 行')]
i2 = [i for i, l in enumerate(L) if l.startswith('    <p style="margin-top:14px">表已排到第 357 行')]
assert len(i1) == 1 and len(i2) == 1, (i1, i2)
i1, i2 = i1[0], i2[0]
assert L[i1].count('表已排到第 358 行') == 1
assert L[i1].count('第 358 行是 Round 359 补的，落点') == 1
assert L[i2].count('表已排到第 357 行') == 1
assert L[i2].count('第 357 行是 Round 358 补的，落点') == 1
L[i2] = L[i2].replace('表已排到第 357 行', '表已排到第 358 行') \
             .replace('第 357 行是 Round 358 补的，落点', '第 357 行是 Round 358 补的，第 358 行是 Round 359 补的，落点')
L[i1] = L[i1].replace('表已排到第 358 行', '表已排到第 359 行') \
             .replace('第 358 行是 Round 359 补的，落点', '第 358 行是 Round 359 补的，第 359 行是 Round 360 补的，落点')
nm = '\n'.join(L)
assert len([x for x in L if x.startswith('<tr><td>')]) == 247
assert nm.count('<tr><td>') == 371, nm.count('<tr><td>')
MAP.write_text(nm)
s2 = NOW.read_text()
b2 = len(s2.encode())
N = s2.split('\n')
t = [i for i, l in enumerate(N) if 'round-358.md' in l and '<li><b>台账</b>' in l]
assert len(t) == 1, t
t = t[0]
for a, b in (('round-358.md', 'round-359.md'), ('三百二十三份', '三百二十四份'),
             ('二百零九条', '二百一十条'), ('十六万八千三百八十六字节', '十六万九千六百五十六字节'),
             ('第 358 行', '第 359 行')):
    assert N[t].count(a) == 1, (a, N[t].count(a))
    N[t] = N[t].replace(a, b)
cards = [i for i, l in enumerate(N) if l.startswith('<li><a class="round"')]
assert len(cards) == 4, cards
assert 'round-358.md' in N[cards[0]], N[cards[0]][:80]
N.insert(cards[0], CARD359)
c355 = [i for i, l in enumerate(N) if 'round-355.md"><b>Round 355' in l]
assert len(c355) == 1, c355
del N[c355[0]]
cards2 = [i for i, l in enumerate(N) if l.startswith('<li><a class="round"')]
assert len(cards2) == 4
assert 'round-359.md' in N[cards2[0]] and 'round-356.md' in N[cards2[3]]
assert len(N) == 227, len(N)
nn = '\n'.join(N)
NOW.write_text(nn)
s3 = IDX.read_text()
b3 = len(s3.encode())
I = s3.split('\n')
assert I[126].endswith('插了两遍、行数 219 而非 218。'), repr(I[126][-40:])
I[126] = I[126] + SEG359
assert I[128].startswith('    分轮记录见第 357 轮 '), repr(I[128])
I[128] = I[128].replace('第 357 轮', '第 358 轮').replace('round-358.md', 'round-359.md').replace('>round-357<', '>round-358<')
assert 'round-359.md">round-358</a>' in I[128]
ni = '\n'.join(I)
assert len(I) == 328
IDX.write_text(ni)
print('map.html  ', b0, '->', len(nm.encode()), len(nm.encode()) - b0)
print('now.html  ', b2, '->', len(nn.encode()), len(nn.encode()) - b2)
print('index.html', b3, '->', len(ni.encode()), len(ni.encode()) - b3)
if os.environ.get('DRY'):
    sys.exit(0)
