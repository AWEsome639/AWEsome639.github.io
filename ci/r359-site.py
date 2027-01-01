import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

ROW = (
    '<tr><td>358</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/round-358.md</code>、<code>docs/rounds/sums-audit.md</code>、'
    '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code>'
    '</td><td>索引两页接上第 357 行、补记页到 167,243、主索引到 173,688、份数句到三百二十二份；'
    '站点三页一笔到 143,163 / 21,862 / 64,365，Now 四卡换 357–354、台账句到二百零八条、'
    '十六万七千二百四十三字节；四份描述型台账按逐页现量收口到十六页合计 467,324；建档 4,709；'
    '对账页表末补 R358 一行；两段表后句连着第三十六轮一起推（357 与 356）；'
    '这一轮两处新坑都在通道上：索引载荷与本机 `cmp` 差两行、落库版漏抄一个 print 循环，'
    '台账 B 载荷里 `insert` 加切片把同一段插了两遍</td></tr>'
)

CARD = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
    'round-358.md"><b>Round 358</b>\u3000索引两页接上第 357 行、份数句到三百二十二份'
    '（<code>3c9e738</code>）；站点三页一笔到 143,163 / 21,862 / 64,365（<code>b4ebd37</code>）；'
    '四份描述型台账按现量收口到 467,324（<code>32ce74a</code> / <code>f08993c</code>）；'
    '建档 4,709（<code>3406a78</code>）与对账页表末一行（<code>3f65de3</code>）。</li>'
)

LATEST = (
    ' Round 358 六笔数据、两仓：索引两页接上第 357 行、到 167,243 与 173,688（<code>3c9e738</code>）；'
    '站点三页一笔到 143,163 / 21,862 / 64,365（<code>b4ebd37</code>），map 补第 357 行、'
    '两段表后句一起推到 357 与 356；四份描述型台账按现量口径分两支收口到 467,324'
    '（<code>32ce74a</code> / <code>f08993c</code>），建档 4,709（<code>3406a78</code>），'
    '另在对账页表末补 R358 一行（<code>3f65de3</code>）。另记：这一轮两处新坑都在通道上——'
    '索引载荷推送后与本机 `cmp` 差两行，落库版漏抄一个 print 循环、行为等价，'
    '用落库版本重跑 `DRY=1` 复核即可；台账 B 载荷里同一段既 `insert` 又拼切片，'
    '插了两遍、行数 219 而非 218。'
)

s = MAP.read_text()
b0 = len(s.encode())
assert b0 == 143163, b0
L = s.split('\n')
assert len(L) == 616
assert sum(1 for x in L if x.startswith('<tr><td>')) == 245
assert s.count('<tr><td>') == 369
assert L[534].startswith('<tr><td>357</td>')
assert L[535] == '    </table>'
L = L[:535] + [ROW] + L[535:]
p1 = [i for i, x in enumerate(L) if x.startswith('    <p style="margin-top:14px">表已排到第 357 行')][0]
p2 = [i for i, x in enumerate(L) if x.startswith('    <p style="margin-top:14px">表已排到第 356 行')][0]
L[p1] = L[p1].replace('表已排到第 357 行', '表已排到第 358 行')
assert L[p1].count('第 357 行是 Round 358 补的，') == 1
L[p1] = L[p1].replace('第 357 行是 Round 358 补的，', '第 357 行是 Round 358 补的，第 358 行是 Round 359 补的，')
L[p2] = L[p2].replace('表已排到第 356 行', '表已排到第 357 行')
assert L[p2].count('第 356 行是 Round 357 补的，') == 1
L[p2] = L[p2].replace('第 356 行是 Round 357 补的，', '第 356 行是 Round 357 补的，第 357 行是 Round 358 补的，')
out_map = '\n'.join(L)
print('map', b0, '->', len(out_map.encode()), 'rows', sum(1 for x in L if x.startswith('<tr><td>')), 'sub', out_map.count('<tr><td>'), 'lines', len(L))

t = NOW.read_text()
c0 = len(t.encode())
assert c0 == 21862, c0
M = t.split('\n')
assert len(M) == 227
assert len(M[95].encode()) == 406
for a, b in (('round-357.md', 'round-358.md'), ('三百二十二份', '三百二十三份'),
             ('二百零八条', '二百零九条'), ('十六万七千二百四十三字节', '十六万八千三百八十六字节'),
             ('第 357 行', '第 358 行')):
    assert M[95].count(a) == 1, (a, M[95].count(a))
    M[95] = M[95].replace(a, b)
assert M[105] == '    <ul class="now">'
assert M[110] == '    </ul>'
assert M[106].find('round-357.md') > 0 and M[109].find('round-354.md') > 0
M = M[:106] + [CARD] + M[106:109] + M[110:]
out_now = '\n'.join(M)
print('now', c0, '->', len(out_now.encode()), 'lines', len(M))

u = IDX.read_text()
d0 = len(u.encode())
assert d0 == 64365, d0
N = u.split('\n')
assert len(N) == 328
assert N[125] == '  <div class="latest">'
assert N[126].startswith('    <b>Latest:</b>')
assert N[126].count('Round 357 六笔数据、两仓') == 1
N[126] = N[126] + LATEST
assert N[128].find('round-357.md') > 0
N[128] = N[128].replace('第 356 轮', '第 357 轮').replace('round-357.md', 'round-358.md').replace('>round-356<', '>round-357<')
out_idx = '\n'.join(N)
print('index', d0, '->', len(out_idx.encode()), 'last', len(N[128].encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(out_map)
NOW.write_text(out_now)
IDX.write_text(out_idx)
