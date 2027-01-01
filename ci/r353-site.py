import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

MAPROW = (
    '<tr><td>352</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/round-352.md</code>、<code>docs/rounds/sums-audit.md</code>、'
    '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
    '<td>索引两页接上第 351 行、补记页到 160,007、主索引到 166,292、份数句到三百一十六份；'
    '站点三页一笔到 136,669 / 22,095 / 60,762，Now 四卡换 351–348、台账句到二百零二条、十六万零七字节；'
    '四份描述型台账按逐页现量收口到十六页合计 457,460；建档 5,116；对账页表末补 R352 一行；'
    '两段表后句连着第三十一轮一起推（352 与 351）；这一轮两处坑：首页新段自引旧名、'
    '「旧名归零」那条不再成立；键入通道将「抄」写成「拄」，同字节只有 cmp 抓得到</td></tr>'
)

CARD = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
    'round-352.md"><b>Round 352</b>\u3000索引两页接上第 351 行、份数句到三百一十六份'
    '（<code>6ea16b0</code>）；站点三页一笔到 136,669 / 22,095 / 60,762（<code>7f2579d</code>）；'
    '四份描述型台账按现量收口到 457,460（<code>d1c1ecb</code> / <code>71b095a</code>）；'
    '建档 5,116（<code>8468478</code>）与对账页表末一行（<code>b7847b5</code>）；'
    '首页新段自引旧名，归零断言要改数。</li>'
)

LATEST = (
    ' Round 352 六笔都落在台账与站点那几页上：索引两页接上第 351 行、补记页到 160,007、'
    '主索引到 166,292（`6ea16b0`）；站点三页一笔到 136,669 / 22,095 / 60,762，`map.html` '
    '补上第 351 行、Now 四卡换 351–348（`7f2579d`）；四份描述型台账按现量收口到 457,460'
    '（`d1c1ecb` / `71b095a`）；建档 5,116（`8468478`）与对账页表末一行（`b7847b5`）。'
    '另记：首页新段自己引了旧档案名，「旧名改指后全页归零」这条不再成立、真值是一；'
    '键入通道将「抄」写成「拄」，两字同为三字节，只有 `cmp` 抓得到。'
)

m = MAP.read_text()
assert m.endswith('\n')
assert len(m.encode()) == 136669, len(m.encode())
assert m.count('表已排到第 351 行') == 1
assert m.count('表已排到第 350 行') == 1
assert m.count('第 351 行是 Round 352 补的') == 1
assert m.count('第 350 行是 Round 351 补的') == 2
assert m.count('<tr><td>') == 363
M = m.split('\n')
p1 = [k for k, l in enumerate(M) if l.startswith('    <p style="margin-top:14px">表已排到第')]
assert len(p1) == 2, p1
a, b = p1
assert a + 1 == b
assert M[a].count('表已排到第 351 行') == 1
assert M[b].count('表已排到第 350 行') == 1
assert M[a].count('第 351 行是 Round 352 补的，落点') == 1
assert M[b].count('第 350 行是 Round 351 补的，落点') == 1
M[a] = M[a].replace('表已排到第 351 行', '表已排到第 352 行')
M[a] = M[a].replace('第 351 行是 Round 352 补的，落点', '第 351 行是 Round 352 补的，第 352 行是 Round 353 补的，落点')
M[b] = M[b].replace('表已排到第 350 行', '表已排到第 351 行')
M[b] = M[b].replace('第 350 行是 Round 351 补的，落点', '第 350 行是 Round 351 补的，第 351 行是 Round 352 补的，落点')
r = [k for k, l in enumerate(M) if l.startswith('<tr><td>351</td><td>')]
assert len(r) == 1, r
i = r[0]
assert M[i + 1].startswith('    </table>')
M.insert(i + 1, MAPROW)
mo = '\n'.join(M)
assert mo.count('<tr><td>') == 364
assert sum(1 for l in mo.split('\n') if l.startswith('<tr><td>')) == 240
assert mo.count('表已排到第 352 行') == 1
assert mo.count('表已排到第 351 行') == 1
assert mo.count('第 351 行是 Round 352 补的') == 2
assert mo.count('第 352 行是 Round 353 补的') == 1
assert mo.count('第 350 行是 Round 351 补的') == 2
assert mo.endswith('\n')
print('map', 136669, '->', len(mo.encode()), 'row', len(MAPROW.encode()))

n = NOW.read_text()
assert n.endswith('\n')
assert len(n.encode()) == 22095, len(n.encode())
N = n.split('\n')
assert N[95].count('round-351.md') == 1
assert N[95].count('三百一十六份') == 1
assert N[95].count('二百零二条') == 1
assert N[95].count('十六万零七字节') == 1
assert N[95].count('第 351 行') == 1
assert len(N[95].encode()) == 391
N[95] = N[95].replace('round-351.md', 'round-352.md')
N[95] = N[95].replace('三百一十六份', '三百一十七份')
N[95] = N[95].replace('二百零二条', '二百零三条')
N[95] = N[95].replace('十六万零七字节', '十六万一千二百九十五字节')
N[95] = N[95].replace('第 351 行', '第 352 行')
u = [k for k, l in enumerate(N) if l.strip() == '<ul class="now">']
assert len(u) == 3, u
k = u[1]
assert N[k + 1].startswith('<li><a class="round" href=') and 'round-351.md' in N[k + 1]
N.insert(k + 1, CARD)
N = [l for l in N if 'rounds/round-348.md' not in l]
assert N[k + 1] == CARD
seq = [N[k + 1 + d].split('rounds/')[1][:9] for d in range(4)]
assert seq == ['round-352', 'round-351', 'round-350', 'round-349'], seq
no = '\n'.join(N)
assert no.count('round-352.md') == 2
assert no.count('round-348.md') == 0
assert no.count('三百一十七份') == 1
assert no.count('十六万一千二百九十五字节') == 1
assert no.endswith('\n')
print('now', 22095, '->', len(no.encode()), 'card', len(CARD.encode()), 'line', len(N[95].encode()))

x = IDX.read_text()
assert x.endswith('\n')
assert len(x.encode()) == 60762, len(x.encode())
assert x.count('round-351') == 2
assert x.count('round-352') == 0
X = x.split('\n')
assert len(X[126].encode()) == 43139
assert X[126].startswith('    <b>Latest:</b> ')
assert X[126].endswith('照表头写计数断言必红。')
X[126] = X[126] + LATEST
assert X[128].count('round-351') == 2
X[128] = X[128].replace('round-351', 'round-352')
xo = '\n'.join(X)
assert xo.count('round-351') == 0
assert xo.count('round-352') == 2
assert xo.count('457,460') == 1
assert xo.endswith('\n')
print('index', 60762, '->', len(xo.encode()), 'seg', len(LATEST.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(mo)
NOW.write_text(no)
IDX.write_text(xo)
