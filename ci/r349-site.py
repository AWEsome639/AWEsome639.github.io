import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

MAPROW = ('<tr><td>348</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
          '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
          '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
          '<code>docs/rounds/round-348.md</code>、<code>docs/rounds/sums-audit.md</code>、'
          '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
          '<td>索引两页接上第 347 行、补记页到 154,960、主索引 161,217、份数句到三百一十三份；'
          '站点三页一笔到 132,265 / 22,054 / 58,280，Now 四卡换 348–345、台账句到一百九十九条、十五万六千二百七十九字节；'
          '四份描述型台账按逐页现量收口到十六页合计 450,533；建档 3,850；对账页表末补 R348 一行；'
          '两段表后句连着第二十七轮一起推（348 与 347）；'
          '这一轮四处坑：两段表后句改完仍差三十四字节、卡片扫描越过文件尾抛 IndexError、份数句住三枚、短链合计住两处</td></tr>')

TAIL346 = '第 347 行是 Round 348 补的，'
TAIL347 = '第 348 行是 Round 349 补的，'
ANCHOR = '落点与一句话都取自'

LEDGER_OLD = ('<code>round-347.md</code>（R36 起共三百一十二份），另有一份主索引和一份 153 起的补记'
              '（一百九十八条、十五万四千九百六十字节，已排到第 347 行）')
LEDGER_NEW = ('<code>round-348.md</code>（R36 起共三百一十三份），另有一份主索引和一份 153 起的补记'
              '（一百九十九条、十五万六千二百七十九字节，已排到第 348 行）')

CARD = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-348.md">'
        '<b>Round 348</b>　索引两页接上第 347 行、份数句到三百一十三份（<code>0c99a27</code>）；'
        '站点三页一笔到 132,265 / 22,054 / 58,280（<code>41173b1</code>）；'
        '四份描述型台账按现量收口到 450,533（<code>179684a</code> / <code>c1af171</code>）；'
        '建档 3,850（<code>c58cb2d</code>）与对账页表末一行（<code>f9508d2</code>）；'
        '两段表后句改完仍差三十四字节，断言须按各自改前量写。</li>')

LATEST_SEG = (' Round 348 六笔数据、两仓：索引两页接上第 347 行、到 154,960 与 161,217（`0c99a27`），份数句到三百一十三份；'
              '站点三页一笔到 132,265 / 22,054 / 58,280（`41173b1`），map 补第 347 行、两段表后句一起推到 347 与 346，'
              'now 四卡换 348–345；四份描述型台账按现量口径分两支收口到 450,533（`179684a` / `c1af171`），'
              '建档 3,850（`c58cb2d`），另在对账页表末补 R348 一行（`f9508d2`）。'
              '另记：两段表后句改完仍差三十四字节、拿「改后必须与改前不同」断言必红；'
              '卡片扫描越过文件尾会抛 IndexError、范围取 `len(N)`；「三百一十二份」在主索引住三枚。')

# ---- map.html ----
m = MAP.read_text()
assert m.endswith('\n')
assert len(m.encode()) == 132265, len(m.encode())
L = m.split('\n')
assert len(L) == 606, len(L)
assert sum(1 for l in L if l.startswith('<tr><td>')) == 235
assert m.count('<tr><td>') == 359
assert m.count('<table') == 4 and m.count('</table>') == 4
assert m.count('表已排到第 347 行') == 1
assert m.count('表已排到第 346 行') == 1
j = [k for k, l in enumerate(L) if l.startswith('<tr><td>347</td>')]
assert len(j) == 1, j
j = j[0]
assert len(L[j].encode()) == 1046
assert L[j + 1] == '    </table>'
L.insert(j + 1, MAPROW)
seg = [k for k, l in enumerate(L) if l.startswith('    <p style="margin-top:14px">表已排到第')]
assert len(seg) == 2, seg
assert L[seg[0]].count('表已排到第 347 行') == 1
assert L[seg[1]].count('表已排到第 346 行') == 1
before0 = len(L[seg[0]].encode())
before1 = len(L[seg[1]].encode())
assert L[seg[0]].count(ANCHOR) == 1 and L[seg[1]].count(ANCHOR) == 1
assert L[seg[0]].count(TAIL346) == 1
L[seg[0]] = L[seg[0]].replace('表已排到第 347 行', '表已排到第 348 行', 1)
L[seg[0]] = L[seg[0]].replace(ANCHOR, TAIL347 + ANCHOR, 1)
L[seg[1]] = L[seg[1]].replace('表已排到第 346 行', '表已排到第 347 行', 1)
L[seg[1]] = L[seg[1]].replace(ANCHOR, TAIL346 + ANCHOR, 1)
map_out = '\n'.join(L)
assert len(map_out.split('\n')) == 607
assert sum(1 for l in map_out.split('\n') if l.startswith('<tr><td>')) == 236
assert map_out.count('<tr><td>') == 360
assert map_out.count('表已排到第 348 行') == 1
assert map_out.count('表已排到第 347 行') == 1
assert map_out.count('表已排到第 346 行') == 0
assert map_out.count('第 348 行是 Round 349 补的') == 1
assert map_out.count('第 347 行是 Round 348 补的') == 2
assert map_out.endswith('\n')

# ---- now.html ----
n = NOW.read_text()
assert n.endswith('\n')
assert len(n.encode()) == 22054, len(n.encode())
N = n.split('\n')
assert len(N) == 227, len(N)
assert [k for k, l in enumerate(N) if l.strip() == '<ul class="now">'][1] == 105
assert N[95].count(LEDGER_OLD) == 1, N[95]
N[95] = N[95].replace(LEDGER_OLD, LEDGER_NEW, 1)
k105 = [k for k, l in enumerate(N) if l.strip() == '<ul class="now">'][1]
assert N[k105 + 1].count('round-347.md') == 1
N.insert(k105 + 1, CARD)
gone = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-344.md">'
g = [k for k, l in enumerate(N) if l.startswith(gone)]
assert len(g) == 1, g
del N[g[0]]
now_out = '\n'.join(N)
cards = [l for l in now_out.split('\n') if l.startswith('<li><a class="round" href=')]
assert len(cards) == 4, len(cards)
order = [c.split('rounds/')[1][:9] for c in cards]
assert order == ['round-348', 'round-347', 'round-346', 'round-345'], order
assert now_out.count('round-344.md') == 0
assert now_out.count('round-348.md') == 2
assert now_out.endswith('\n')

# ---- index.html ----
i = IDX.read_text()
assert i.endswith('\n')
assert len(i.encode()) == 58280, len(i.encode())
I = i.split('\n')
assert len(I) == 328, len(I)
assert I[126].startswith('    <b>Latest:</b> ')
assert I[126].count('round-347') == 0
I[126] = I[126] + LATEST_SEG
assert I[128] == '    分轮记录见第 347 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-347.md">round-347</a>。', I[128]
I[128] = I[128].replace('第 347 轮', '第 348 轮').replace('round-347', 'round-348')
idx_out = '\n'.join(I)
assert idx_out.count('round-347') == 0
assert idx_out.count('round-348') == 2, idx_out.count('round-348')
assert idx_out.endswith('\n')

print('map', 132265, '->', len(map_out.encode()),
      'row', len(MAPROW.encode()), 'seg0', before0, '->', len(L[seg[0]].encode()),
      'seg1', before1, '->', len(L[seg[1]].encode()))
print('now', 22054, '->', len(now_out.encode()), 'card', len(CARD.encode()),
      'ledger', len(N[95].encode()))
print('index', 58280, '->', len(idx_out.encode()), 'seg', len(LATEST_SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(map_out)
NOW.write_text(now_out)
IDX.write_text(idx_out)
