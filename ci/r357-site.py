import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

MAP_ROW = (
    '<tr><td>356</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/round-356.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、'
    '<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>'
    '索引两页接上第 355 行、补记页到 166,188、主索引到 172,602、份数句到三百二十份；'
    '站点三页一笔到 141,041 / 21,980 / 63,101，Now 四卡换 355–352、台账句到二百零六条、'
    '十六万五千零六十八字节；四份描述型台账按逐页现量收口到十六页合计 464,056；'
    '建档 4,783；对账页表末补 R356 一行；两段表后句连着第三十五轮一起推（356 与 355）；'
    '这一轮的坑全在数枚数：`462,524` 三枚与四枚、三页字节各两枚、`49506a2` 四枚'
    '</td></tr>'
)

NOW_CARD = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-356.md">'
    '<b>Round 356</b>\u3000索引两页接上第 355 行、份数句到三百二十份（<code>4e26e44</code>）；'
    '站点三页一笔到 141,041 / 21,980 / 63,101（<code>49506a2</code>）；'
    '四份描述型台账按现量收口到 464,056（<code>c8ea1ad</code> / <code>4cc4d5b</code>）；'
    '建档 4,783（<code>e1ade29</code>）与对账页表末一行（<code>eb617b6</code>）。</li>'
)

IDX_SEG = (
    ' R356 六笔照旧：索引两页接上第 355 行、补记页到 166,188、主索引到 172,602（`4e26e44`）；'
    '站点三页一笔到 141,041 / 21,980 / 63,101，`map.html` 补上第 355 行、Now 四卡换 355–352（`49506a2`）；'
    '四份描述型台账按现量收口到 464,056（`c8ea1ad` / `4cc4d5b`）；'
    '建档 4,783（`e1ade29`）与对账页表末一行（`eb617b6`）。'
    '另记：这一轮四处红都是枚数——核对单里 `462,524` 四枚、三页字节各两枚、`49506a2` 四枚；'
    '`62,556` 在导航审计里没归零，因历史条还留着旧数。'
)

# --- map.html ---
s = MAP.read_text()
b0 = len(s.encode())
assert b0 == 141041, b0
L = s.split('\n')
assert len(L) == 614
assert sum(1 for x in L if x.startswith('<tr><td>')) == 243
assert s.count('<tr><td>') == 367
i = 532
assert L[i].startswith('<tr><td>355</td>')
assert len(L[i].encode()) == 1002
L.insert(i + 1, MAP_ROW)
p1 = [k for k, x in enumerate(L) if x.startswith('    <p style="margin-top:14px">表已排到第')]
assert len(p1) == 2, p1
a, b = p1
assert '表已排到第 355 行' in L[a]
assert '表已排到第 354 行' in L[b]
L[a] = L[a].replace('表已排到第 355 行', '表已排到第 356 行', 1)
L[a] = L[a].replace('第 355 行是 Round 356 补的，', '第 355 行是 Round 356 补的，第 356 行是 Round 357 补的，', 1)
L[b] = L[b].replace('表已排到第 354 行', '表已排到第 355 行', 1)
L[b] = L[b].replace('第 354 行是 Round 355 补的，', '第 354 行是 Round 355 补的，第 355 行是 Round 356 补的，', 1)
t = '\n'.join(L)
b1 = len(t.encode())
print('map.html', b0, '->', b1, 'row', len(MAP_ROW.encode()), 'lines', len(L))
assert len(L) == 615
assert sum(1 for x in L if x.startswith('<tr><td>')) == 244
assert t.count('<tr><td>') == 368
assert t.count('表已排到第 356 行') == 1
assert t.count('表已排到第 355 行') == 1
assert t.count('第 356 行是 Round 357 补的，') == 1
assert t.count('第 355 行是 Round 356 补的，') == 2
assert t.count('<table') == 4 and t.count('</table>') == 4

# --- now.html ---
n = NOW.read_text()
d0 = len(n.encode())
assert d0 == 21980, d0
N = n.split('\n')
assert len(N) == 227
assert N[95].count('round-355.md') == 1
assert len(N[95].encode()) == 400
N[95] = (N[95]
         .replace('round-355.md', 'round-356.md', 1)
         .replace('三百二十份', '三百二十一份', 1)
         .replace('二百零六条', '二百零七条', 1)
         .replace('十六万五千零六十八字节', '十六万六千一百八十八字节', 1)
         .replace('第 355 行', '第 356 行', 1))
k = 105
assert N[k].strip() == '<ul class="now">'
N.insert(k + 1, NOW_CARD)
N = [x for x in N if not (x.startswith('<li><a class="round"') and 'round-352.md' in x)]
q = [j for j, x in enumerate(N) if x.strip() == '<ul class="now">'][1]
seq = [N[j].split('rounds/')[1][:9] for j in range(q + 1, q + 5)]
print('now cards', seq)
assert seq == ['round-356', 'round-355', 'round-354', 'round-353'], seq
u = '\n'.join(N)
d1 = len(u.encode())
print('now.html', d0, '->', d1, 'card', len(NOW_CARD.encode()), 'ledger', len(N[95].encode()))
assert u.count('round-356') == 2
assert u.count('round-352') == 0
assert len(N) == 227

# --- index.html ---
h = IDX.read_text()
e0 = len(h.encode())
assert e0 == 63101, e0
H = h.split('\n')
assert len(H) == 328
assert H[126].startswith('    <b>Latest:</b> ')
assert H[126].endswith('归零断言真值就是零。')
assert H[128].count('round-355') == 2
H[126] = H[126] + IDX_SEG
H[128] = (H[128].replace('第 354 轮', '第 355 轮', 1)
          .replace('round-355.md', 'round-356.md', 1)
          .replace('round-355<', 'round-356<', 1))
w = '\n'.join(H)
e1 = len(w.encode())
print('index.html', e0, '->', e1, 'seg', len(IDX_SEG.encode()))
assert H[128].count('round-356') == 2, H[128]
assert w.count('round-355') == 0
assert w.count('round-356') == 2
assert len(H) == 328

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(t)
NOW.write_text(u)
IDX.write_text(w)
