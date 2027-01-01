import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

MAP_ROW = (
    '<tr><td>355</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/round-355.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、'
    '<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>'
    '索引两页接上第 354 行、补记页到 163,981、主索引到 170,472、份数句到三百一十九份；'
    '站点三页一笔到 139,970 / 22,064 / 62,556，Now 四卡换 354–351、台账句到二百零五条、'
    '十六万三千九百八十一字节；四份描述型台账按逐页现量收口到十六页合计 462,524；'
    '建档 4,566；对账页表末补 R355 一行；两段表后句连着第三十四轮一起推（355 与 354）；'
    '这一轮的坑只一处：短链总账里 `460,894` 与 `462,524` 改前各住两枚，照一枚或三枚写都红'
    '</td></tr>'
)

NOW_CARD = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-355.md">'
    '<b>Round 355</b>\u3000索引两页接上第 354 行、份数句到三百一十九份（<code>802dea9</code>）；'
    '站点三页一笔到 139,970 / 22,064 / 62,556（<code>32e4393</code>）；'
    '四份描述型台账按现量收口到 462,524（<code>5bf5bb2</code> / <code>3426e1b</code>）；'
    '建档 4,566（<code>44b93c6</code>）与对账页表末一行（<code>5ce0dbc</code>）。</li>'
)

IDX_SEG = (
    ' R355 六笔照旧：索引两页接上第 354 行、补记页到 163,981、主索引到 170,472（`802dea9`）；'
    '站点三页一笔到 139,970 / 22,064 / 62,556，`map.html` 补上第 354 行、Now 四卡换 354–351（`32e4393`）；'
    '四份描述型台账按现量收口到 462,524（`5bf5bb2` / `3426e1b`）；'
    '建档 4,566（`44b93c6`）与对账页表末一行（`5ce0dbc`）。'
    '另记：短链总账里 `460,894` 与 `462,524` 改前各住两枚，照一枚写、照三枚改都红；'
    '这轮新段没引旧名，归零断言真值就是零。'
)

# --- map.html ---
s = MAP.read_text()
b0 = len(s.encode())
assert b0 == 139970, b0
L = s.split('\n')
assert len(L) == 613
assert sum(1 for x in L if x.startswith('<tr><td>')) == 242
assert s.count('<tr><td>') == 366
i = 531
assert L[i].startswith('<tr><td>354</td>')
assert len(L[i].encode()) == 1039
L.insert(i + 1, MAP_ROW)
p1 = [k for k, x in enumerate(L) if x.startswith('    <p style="margin-top:14px">表已排到第')]
assert len(p1) == 2, p1
a, b = p1
assert '表已排到第 354 行' in L[a]
assert '表已排到第 353 行' in L[b]
L[a] = L[a].replace('表已排到第 354 行', '表已排到第 355 行', 1)
L[a] = L[a].replace('第 354 行是 Round 355 补的，', '第 354 行是 Round 355 补的，第 355 行是 Round 356 补的，', 1)
L[b] = L[b].replace('表已排到第 353 行', '表已排到第 354 行', 1)
L[b] = L[b].replace('第 353 行是 Round 354 补的，', '第 353 行是 Round 354 补的，第 354 行是 Round 355 补的，', 1)
t = '\n'.join(L)
b1 = len(t.encode())
print('map.html', b0, '->', b1, 'row', len(MAP_ROW.encode()), 'lines', len(L))
assert len(L) == 614
assert sum(1 for x in L if x.startswith('<tr><td>')) == 243
assert t.count('<tr><td>') == 367
assert t.count('表已排到第 355 行') == 1
assert t.count('表已排到第 354 行') == 1
assert t.count('第 355 行是 Round 356 补的，') == 1
assert t.count('第 354 行是 Round 355 补的，') == 2
assert t.count('<table') == 4 and t.count('</table>') == 4

# --- now.html ---
n = NOW.read_text()
d0 = len(n.encode())
assert d0 == 22064, d0
N = n.split('\n')
assert len(N) == 227
assert N[95].count('round-354.md') == 1
assert len(N[95].encode()) == 406
for k, v in [('三百一十九份', 1), ('二百零五条', 1), ('十六万三千九百八十一字节', 1), ('第 354 行', 1)]:
    assert N[95].count(k) == v, k
N[95] = (N[95]
         .replace('round-354.md', 'round-355.md', 1)
         .replace('三百一十九份', '三百二十份', 1)
         .replace('二百零五条', '二百零六条', 1)
         .replace('十六万三千九百八十一字节', '十六万五千零六十八字节', 1)
         .replace('第 354 行', '第 355 行', 1))
k = 105
assert N[k].strip() == '<ul class="now">'
N.insert(k + 1, NOW_CARD)
# drop the card pushed out: round-351
N = [x for x in N if not (x.startswith('<li><a class="round"') and 'round-351.md' in x)]
q = [j for j, x in enumerate(N) if x.strip() == '<ul class="now">'][1]
seq = []
for j in range(q + 1, q + 5):
    seg = N[j].split('rounds/')[1][:9]
    seq.append(seg)
print('now cards', seq)
assert seq == ['round-355', 'round-354', 'round-353', 'round-352'], seq
u = '\n'.join(N)
d1 = len(u.encode())
print('now.html', d0, '->', d1, 'card', len(NOW_CARD.encode()), 'ledger', len(N[95].encode()))
assert u.count('round-355') == 2
assert u.count('round-354') == 1
assert u.count('round-351') == 0
assert len(N) == 227

# --- index.html ---
h = IDX.read_text()
e0 = len(h.encode())
assert e0 == 62556, e0
H = h.split('\n')
assert len(H) == 328
assert H[126].startswith('    <b>Latest:</b> ')
assert H[126].endswith('归零断言本轮真值就是零。')
assert H[128].count('round-354') == 2
H[126] = H[126] + IDX_SEG
H[128] = H[128].replace('第 353 轮', '第 354 轮', 1).replace('round-354.md', 'round-355.md', 1).replace('round-354<', 'round-355<', 1)
w = '\n'.join(H)
e1 = len(w.encode())
print('index.html', e0, '->', e1, 'seg', len(IDX_SEG.encode()))
assert H[128].count('round-355') == 2, H[128]
assert w.count('round-354') == 0
assert w.count('round-355') == 2
assert len(H) == 328

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(t)
NOW.write_text(u)
IDX.write_text(w)
