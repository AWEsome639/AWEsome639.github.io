import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

MAP_ROW = (
    '<tr><td>357</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/round-357.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、'
    '<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
    '<td>索引两页接上第 356 行、补记页到 166,188、主索引到 172,602、份数句到三百二十一份；'
    '站点三页一笔到 142,092 / 21,932 / 63,672，Now 四卡换 356–353、台账句到二百零七条、'
    '十六万六千一百八十八字节；四份描述型台账按逐页现量收口到十六页合计 465,630；建档 4,576；'
    '对账页表末补 R357 一行；两段表后句连着第三十六轮一起推（356 与 355）；'
    '这一轮的坑在「新段自己复述旧常数」：`三百二十份` 归零断言不成立、`49506a2` 住三枚</td></tr>'
)

NOW_LEDGER = (
    '      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，'
    '现写到 <code>round-357.md</code>（R36 起共三百二十二份），另有一份主索引和一份 153 起的补记'
    '（二百零八条、十六万七千二百四十三字节，已排到第 357 行）；'
    '主台账从 Round 1 记到 Round 35，拆分计划已经写在索引的末尾。</span></li>'
)

CARD_357 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-357.md">'
    '<b>Round 357</b>\u3000索引两页接上第 356 行、份数句到三百二十一份（<code>a576243</code>）；'
    '站点三页一笔到 142,092 / 21,932 / 63,672（<code>905f6b6</code>）；'
    '四份描述型台账按现量收口到 465,630（<code>96ab4e0</code> / <code>717d576</code>）；'
    '建档 4,576（<code>3f4ad646</code>）与对账页表末一行（<code>68c9b54</code>）。</li>'
)

IDX_SEG = (
    ' Round 357 六笔数据、两仓：索引两页接上第 356 行、到 166,188 与 172,602（<code>a576243</code>）；'
    '站点三页一笔到 142,092 / 21,932 / 63,672（<code>905f6b6</code>），map 补第 356 行、'
    '两段表后句一起推到 356 与 355；四份描述型台账按现量口径分两支收口到 465,630'
    '（<code>96ab4e0</code> / <code>717d576</code>），建档 4,576（<code>3f4ad646</code>），'
    '另在对账页表末补 R357 一行（<code>68c9b54</code>）。另记：这一轮两处红都是枚数——'
    '新段自己复述旧常数，`三百二十份` 归零断言不成立、`49506a2` 住三枚；'
    '`62,556` 在导航审计里没有归零，因历史条里还留着旧数。'
)

# --- map.html ---
s = MAP.read_text()
b0 = len(s.encode())
assert b0 == 142092, b0
L = s.split('\n')
assert len(L) == 615
assert L[533].startswith('<tr><td>356</td>'), L[533][:20]
assert len(L[533].encode()) == 982
assert L[534].strip() == '</table>'
assert L[535].startswith('    <p style="margin-top:14px">表已排到第 356 行，')
assert L[536].startswith('    <p style="margin-top:14px">表已排到第 355 行，')
L.insert(534, MAP_ROW)
L[536] = L[536].replace('表已排到第 356 行，', '表已排到第 357 行，', 1)
L[536] = L[536].replace('第 356 行是 Round 357 补的，',
                        '第 356 行是 Round 357 补的，第 357 行是 Round 358 补的，', 1)
L[537] = L[537].replace('表已排到第 355 行，', '表已排到第 356 行，', 1)
L[537] = L[537].replace('第 355 行是 Round 356 补的，',
                        '第 355 行是 Round 356 补的，第 356 行是 Round 357 补的，', 1)
m = '\n'.join(L)
b1 = len(m.encode())
print('map.html', b0, '->', b1, 'row', len(MAP_ROW.encode()))
assert len(L) == 616
assert m.count('<tr><td>') == 369, m.count('<tr><td>')
assert sum(1 for x in L if x.startswith('<tr><td>')) == 245
assert m.count('表已排到第 357 行，') == 1
assert m.count('表已排到第 356 行，') == 1
assert m.count('第 357 行是 Round 358 补的，') == 1
assert m.count('第 356 行是 Round 357 补的，') == 2

# --- now.html ---
n = NOW.read_text()
c0 = len(n.encode())
assert c0 == 21932, c0
N = n.split('\n')
assert len(N) == 227
assert N[95].startswith('      <li><b>台账</b><span>每十五分钟一轮：')
assert 'round-356.md' in N[95] and '十六万六千一百八十八字节' in N[95]
assert N[106].count('round-356.md') == 1
assert N[109].count('round-353.md') == 1
N[95] = NOW_LEDGER
N2 = N[:106] + [CARD_357] + N[106:109] + N[110:]
q = '\n'.join(N2)
c1 = len(q.encode())
print('now.html', c0, '->', c1, 'card', len(CARD_357.encode()), 'ledger', len(NOW_LEDGER.encode()))
assert len(N2) == 227
assert q.count('round-357.md') == 2
assert q.count('round-353.md') == 0
assert q.count('十六万七千二百四十三字节') == 1
assert q.count('三百二十二份') == 1
assert q.count('二百零八条') == 1

# --- index.html ---
i0 = IDX.read_text()
d0 = len(i0.encode())
assert d0 == 63672, d0
I = i0.split('\n')
assert len(I) == 328
assert I[126].startswith('    <b>Latest:</b> ')
assert '`62,556` 在导航审计里没归零' in I[126]
assert I[127].startswith('    十六页的正文都还在，')
assert '第 355 轮' in I[128] and 'round-356' in I[128]
I[126] = I[126] + IDX_SEG
I[128] = I[128].replace('第 355 轮', '第 356 轮', 1).replace('round-356', 'round-357', 1)
z = '\n'.join(I)
d1 = len(z.encode())
print('index.html', d0, '->', d1, 'seg', len(IDX_SEG.encode()))
assert len(I) == 328
assert z.count('round-355') == 0
assert z.count('round-356') == 1
assert z.count('round-357') == 1
assert z.count('465,630') == 1

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(m)
NOW.write_text(q)
IDX.write_text(z)
