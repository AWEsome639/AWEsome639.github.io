import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MP = ROOT / 'map.html'
NW = ROOT / 'now.html'
IX = ROOT / 'index.html'

MAP_ROW = (
    '<tr><td>350</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/round-350.md</code>、<code>docs/rounds/sums-audit.md</code>、'
    '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
    '<td>索引两页接上第 349 行、补记页到 159,003、主索引到 165,087、份数句到三百一十五份；'
    '站点三页一笔到 134,485 / 22,069 / 59,655，Now 四卡换 349–346、台账句到二百条、十五万九千零三字节；'
    '四份描述型台账按逐页现量收口到十六页合计 454,143；建档 4,110；对账页表末补 R350 一行；'
    '两段表后句连着第二十九轮一起推（350 与 349）；另追一笔算式订正、字节不变；'
    '这一轮四处坑：份数句改完仍住五枚、map 两段尾句改后住两枚、now 的份数只住台账句一处、补记页那行长了六十一字节</td></tr>'
)

CARD = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-350.md">'
    '<b>Round 350</b>　索引两页接上第 349 行、份数句到三百一十四份（<code>bbf5612</code>）；'
    '站点三页一笔到 134,485 / 22,069 / 59,655（<code>f7bc525</code>）；'
    '四份描述型台账按现量收口到 454,143（<code>36e6dae</code> / <code>be97969</code>）；'
    '建档 4,110（<code>6c0de80</code>）与对账页表末一行（<code>1137e8a</code>）；'
    '另追一笔算式订正（<code>53667ab</code>），将「合 70」改回 68。</li>'
)

LEDGER = (
    '      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，'
    '现写到 <code>round-350.md</code>（R36 起共三百一十五份），'
    '另有一份主索引和一份 153 起的补记（二百零一条、十五万九千零三字节，已排到第 350 行）；'
    '主台账从 Round 1 记到 Round 35，拆分计划已经写在索引的末尾。</span></li>'
)

IX_TAIL = (
    ' Round 350 六笔数据、两仓：索引两页接上第 349 行、到 157,659 与 163,704（`bbf5612`），份数句到三百一十四份；'
    '站点三页一笔到 134,485 / 22,069 / 59,655（`f7bc525`），map 补第 349 行、两段表后句一起推到 349 与 348，now 四卡换 349–346；'
    '四份描述型台账按现量口径分两支收口到 454,143（`36e6dae` / `be97969`），建档 4,110（`6c0de80`），'
    '另在对账页表末补 R350 一行（`1137e8a`），并追一笔算式订正（`53667ab`）。'
    '另记：份数句改到「三百一十四份」后全页仍住五枚、map 两段尾句改后住两枚；'
    '「合 70」实为 68，纯数字替换字节不变、`ls-tree` 看不出，只能读字核对。'
)

# --- map.html ---
s = MP.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 134485, len(s.encode())
M = s.split('\n')
last = [k for k, l in enumerate(M) if l.startswith('<tr><td>349</td>')]
assert len(last) == 1, last
p = last[0]
assert M[p + 1] == '    </table>'
M.insert(p + 1, MAP_ROW)
paras = [k for k, l in enumerate(M) if l.startswith('    <p style="margin-top:14px">表已排到第')]
assert len(paras) == 2, paras
a, b = paras
assert M[a].startswith('    <p style="margin-top:14px">表已排到第 349 行，')
assert M[b].startswith('    <p style="margin-top:14px">表已排到第 348 行，')
assert M[a].count('，第 349 行是 Round 350 补的，落点') == 1
assert M[b].count('，第 348 行是 Round 349 补的，落点') == 1
M[a] = M[a].replace('表已排到第 349 行，', '表已排到第 350 行，', 1)
M[a] = M[a].replace('，第 349 行是 Round 350 补的，落点', '，第 349 行是 Round 350 补的，第 350 行是 Round 351 补的，落点', 1)
M[b] = M[b].replace('表已排到第 348 行，', '表已排到第 349 行，', 1)
M[b] = M[b].replace('，第 348 行是 Round 349 补的，落点', '，第 348 行是 Round 349 补的，第 349 行是 Round 350 补的，落点', 1)
map_out = '\n'.join(M)

# --- now.html ---
t = NW.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 22069, len(t.encode())
N = t.split('\n')
assert N[95].startswith('      <li><b>台账</b><span>')
assert len(N[95].encode()) == 400, len(N[95].encode())
N[95] = LEDGER
uls = [k for k, l in enumerate(N) if l.strip() == '<ul class="now">']
assert uls == [91, 105, 186], uls
k = uls[1]
assert N[k + 1].split('rounds/')[1].startswith('round-349.md')
N.insert(k + 1, CARD)
q = [i for i, l in enumerate(N) if 'docs/rounds/round-346.md' in l]
assert len(q) == 1, q
del N[q[0]]
seq = [N[k + 1 + i].split('rounds/')[1][:9] for i in range(4)]
assert seq == ['round-350', 'round-349', 'round-348', 'round-347'], seq
now_out = '\n'.join(N)

# --- index.html ---
u = IX.read_text()
assert u.endswith('\n')
assert len(u.encode()) == 59655, len(u.encode())
X = u.split('\n')
assert X[126].startswith('    <b>Latest:</b> ')
assert X[126].count('Round 349 六笔数据') == 1
X[126] = X[126] + IX_TAIL
assert X[128].count('第 349 轮') == 1 and X[128].count('round-349') == 2
X[128] = X[128].replace('第 349 轮', '第 350 轮').replace('round-349', 'round-350')
ix_out = '\n'.join(X)

print('map', 134485, '->', len(map_out.encode()), 'row', len(MAP_ROW.encode()))
print('now', 22069, '->', len(now_out.encode()), 'ledger', len(LEDGER.encode()), 'card', len(CARD.encode()))
print('index', 59655, '->', len(ix_out.encode()), 'tail', len(IX_TAIL.encode()))
print('  map tr', sum(1 for l in map_out.split('\n') if l.startswith('<tr><td>')), 'lines', len(map_out.split('\n')))
print('  index round-350', ix_out.count('round-350'), 'round-349', ix_out.count('round-349'))
print('  now round-350', now_out.count('round-350'))

if os.environ.get('DRY'):
    sys.exit(0)

MP.write_text(map_out)
NW.write_text(now_out)
IX.write_text(ix_out)
