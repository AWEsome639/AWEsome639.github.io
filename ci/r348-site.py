import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'
HEAD = 'https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'

MAP_ROW = (
    '<tr><td>347</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/round-347.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、'
    '<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>'
    '索引两页接上第 346 行、补记页到 153,602、主索引 159,899、份数句到三百一十二份；'
    '站点三页一笔到 131,150 / 22,066 / 57,567，Now 四卡换 346–343、台账句到一百九十七条、十五万三千六百零二字节；'
    '四份描述型台账按逐页现量收口到十六页合计 448,717；建档 3,608；对账页表末补 R347 一行；'
    '两段表后句连着第二十六轮一起推（347 与 346）；'
    '这一轮四处坑：补记页行宽又长三十二字节、两段表后句尾锚同句、台账句字节持平而净短全出换卡、新短号按旧的那枚数'
    '</td></tr>'
)

CARD = (
    '<li><a class="round" href="' + HEAD + 'round-347.md"><b>Round 347</b>\u3000'
    '索引两页接上第 346 行、份数句到三百一十二份（<code>72d12a7</code>）；'
    '站点三页一笔到 131,150 / 22,066 / 57,567（<code>0460a54</code>）；'
    '四份描述型台账按现量收口到 448,717（<code>1981c6f</code> / <code>7283d18</code>）；'
    '建档 3,608（<code>d830472</code>）与对账页表末一行（<code>9e3a497</code>）；'
    '台账句五处换字后字节持平，净短十三全出换卡。</li>'
)

LATEST = (
    ' Round 347 六笔数据、两仓：索引两页接上第 346 行、到 153,602 与 159,899（<code>72d12a7</code>）；'
    '站点三页一笔到 131,150 / 22,066 / 57,567（<code>0460a54</code>）；'
    '四份描述型台账按现量口径分两支收口到 448,717（<code>1981c6f</code> / <code>7283d18</code>），'
    '建档 3,608（<code>d830472</code>），另在对账页表末补 R347 一行（<code>9e3a497</code>）。'
    '另记：补记页那行又长三十二字节，行宽须现量；map 两段表后句尾锚仍同句、按行号分开改后各验一枚；'
    'now 台账句五处换字后字节持平、净短十三全从换卡出；'
    '`count` 里站点短号若写成新的那枚必然零命中，该数的是旧短号。'
)

# ---- map.html ----
s = MAP.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 131150, len(s.encode())
M = s.split('\n')
assert len(M) == 605, len(M)
assert sum(1 for l in M if l.startswith('<tr><td>')) == 234
assert s.count('<tr><td>') == 358
rows = [k for k, l in enumerate(M) if l.startswith('<tr><td>346</td>')]
assert len(rows) == 1, rows
j = rows[0]
assert M[j + 1] == '    </table>', repr(M[j + 1])
M.insert(j + 1, MAP_ROW)
head = [k for k, l in enumerate(M) if l.startswith('    <p style="margin-top:14px">表已排到第')]
assert len(head) == 2, head
a, b = head
assert M[a].startswith('    <p style="margin-top:14px">表已排到第 346 行'), M[a][:80]
assert M[b].startswith('    <p style="margin-top:14px">表已排到第 345 行'), M[b][:80]
assert M[a].count('落点与一句话都取自') == 1 and M[b].count('落点与一句话都取自') == 1
old_a = M[a]
M[a] = (M[a].replace('表已排到第 346 行', '表已排到第 347 行')
        .replace('，落点与一句话都取自', '，第 347 行是 Round 348 补的，落点与一句话都取自'))
M[b] = (M[b].replace('表已排到第 345 行', '表已排到第 346 行')
        .replace('，落点与一句话都取自', '，第 346 行是 Round 347 补的，落点与一句话都取自'))
assert M[a] != old_a
assert M[a].count('第 347 行是 Round 348 补的') == 1
assert M[b].count('第 346 行是 Round 347 补的') == 1
assert M[a].startswith('    <p style="margin-top:14px">表已排到第 347 行')
assert M[b].startswith('    <p style="margin-top:14px">表已排到第 346 行')
mo = '\n'.join(M)
assert mo.endswith('\n')
assert mo.count('<tr><td>') == 359
assert mo.count('表已排到第 347 行') == 1
print('map', 131150, '->', len(mo.encode()),
      'row', len(MAP_ROW.encode()),
      'para a +', len(M[a].encode()) - len(old_a.encode()), 'para b +', len(M[b].encode()) - 2936)

# ---- now.html ----
n = NOW.read_text()
assert n.endswith('\n')
assert len(n.encode()) == 22066, len(n.encode())
N = n.split('\n')
assert len(N) == 227, len(N)
ul = [k for k, l in enumerate(N) if l.strip() == '<ul class="now">']
assert len(ul) == 3, ul
k = ul[1]
led = k - 10
assert N[led].lstrip().startswith('<li><b>台账</b>'), N[led][:40]
assert len(N[led].encode()) == 406, len(N[led].encode())
old_led = N[led]
N[led] = (N[led].replace('<code>round-346.md</code>', '<code>round-347.md</code>')
          .replace('三百一十一份', '三百一十二份')
          .replace('一百九十七条', '一百九十八条')
          .replace('十五万三千六百零二字节', '十五万四千九百六十字节')
          .replace('已排到第 346 行', '已排到第 347 行'))
assert N[led] != old_led
assert 'round-347.md' in N[led] and '三百一十二份' in N[led] and '一百九十八条' in N[led]
assert '十五万四千九百六十字节' in N[led] and '第 347 行' in N[led]
cards = [x for x in range(k + 1, len(N)) if N[x].startswith('<li><a class="round" href="')]
assert len(cards) >= 4, cards[:6]
first = cards[0]
assert 'round-346.md' in N[first]
N.insert(first, CARD)
old = [x for x, l in enumerate(N) if l.startswith('<li><a class="round" href="') and HEAD + 'round-343.md"' in l]
assert len(old) == 1, old
del N[old[0]]
four = [x for x, l in enumerate(N) if l.startswith('<li><a class="round" href="')]
nums = [N[x].split('rounds/')[1][:9] for x in four]
assert nums == ['round-347', 'round-346', 'round-345', 'round-344'], nums
no = '\n'.join(N)
assert no.endswith('\n')
assert no.count('round-347.md') == 2
assert no.count('round-343') == 0
print('now', 22066, '->', len(no.encode()), 'card', len(CARD.encode()),
      'led', len(old_led.encode()), '->', len(N[led].encode()))

# ---- index.html ----
p = IDX.read_text()
assert p.endswith('\n')
assert len(p.encode()) == 57567, len(p.encode())
P = p.split('\n')
assert len(P) == 328, len(P)
li = [x for x, l in enumerate(P) if l.startswith('    <b>Latest:</b> ')]
assert len(li) == 1, li
L126 = P[li[0]]
assert L126.endswith('补记页那行还住一枚。'), L126[-40:]
before = len(L126.encode())
P[li[0]] = L126 + LATEST
assert P[li[0]].endswith('该数的是旧短号。')
tail = [x for x, l in enumerate(P) if l.startswith('    分轮记录见第 ') and 'round-346' in l]
assert len(tail) == 1, tail
t = tail[0]
P[t] = P[t].replace('第 346 轮', '第 347 轮').replace('round-346.md', 'round-347.md').replace('>round-346<', '>round-347<')
assert P[t].count('round-347') == 2 and 'round-346' not in P[t]
po = '\n'.join(P)
assert po.endswith('\n')
assert po.count('round-346') == 0
print('index', 57567, '->', len(po.encode()), 'latest', len(LATEST.encode()),
      'line126', before, '->', len(P[li[0]].encode()), 'tail', len(P[t].encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(mo)
NOW.write_text(no)
IDX.write_text(po)
