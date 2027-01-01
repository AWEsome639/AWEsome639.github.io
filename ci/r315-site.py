import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SB = '\u3000'

# ---------- map.html ----------
MAP = ROOT / 'map.html'
W = MAP.read_text(encoding='utf-8').split('\n')
rows = [i for i, l in enumerate(W) if l.startswith('<tr><td>313</td>')]
assert len(rows) == 1, rows
r = rows[0]
assert W[r + 1][:13] == '    </table>', repr(W[r + 1][:30])
NEWROW = ("<tr><td>314</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、"
    "<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、"
    "<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-314.md</code>、<code>docs/ci/</code>、"
    "<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>"
    "索引两页接上第 313 行、补记页到 109,667、主索引 120,954、份数句到二百七十八份；"
    "站点三页一笔到 96,368 / 21,904 / 36,903，Now 四卡换 310–313、台账句到一百六十四条、十万九千六百六十七字节；"
    "四份描述型台账分两支收口到十六页合计 393,109；建档 3,120；"
    "这一轮栽在载荷源头：根目录按层数循环数多算一层，断言里的常数也写歪一处</td></tr>")
W = W[:r + 1] + [NEWROW] + W[r + 1:]

after = [i for i, l in enumerate(W) if '表已排到第 313 行' in l]
assert len(after) == 1, after
a = after[0]
s = W[a]
assert s.count('表已排到第 313 行') == 1
assert s.count('第 313 行是 Round 314 补的') == 1
assert s.count('落点与一句话都取自各轮自己的档案') == 1
s = s.replace('表已排到第 313 行', '表已排到第 314 行')
s = s.replace('第 313 行是 Round 314 补的', '第 313 行是 Round 314 补的，第 314 行是 Round 315 补的')
W[a] = s
new_w = '\n'.join(W)
assert new_w.count('<tr><td>314</td>') == 1

# ---------- now.html ----------
NOW = ROOT / 'now.html'
N = NOW.read_text(encoding='utf-8').split('\n')
led = [i for i, l in enumerate(N) if 'round-313.md' in l and '一百六十四条' in l]
assert len(led) == 1, led
li = led[0]
t = N[li]
for old, new in [('round-313.md', 'round-314.md'), ('共二百七十八份', '共二百七十九份'),
                 ('一百六十四条', '一百六十五条'), ('十万九千六百六十七字节', '十一万一千一百二十七字节'),
                 ('已排到第 313 行', '已排到第 314 行')]:
    assert t.count(old) == 1, (old, t.count(old))
    t = t.replace(old, new)
N[li] = t

CARD = ("<li><a class=\"round\" href=\"https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-314.md\">"
    "<b>Round 314</b>" + SB + "索引两页接上第 313 行、份数句到二百七十八份（<code>c5332dc</code>）；"
    "站点三页一笔到 96,368 / 21,904 / 36,903（<code>d85a36e</code>）；"
    "四份描述型台账分两支收口到 393,109（<code>bfece84</code> / <code>e65a123</code>）；"
    "建档 3,120（<code>bd89f41</code>）；另记一坑：根目录别按层数循环数，`.parent` 那一次已算过。</li>")
cards = [i for i, l in enumerate(N) if 'class="round" href' in l]
assert len(cards) == 4, cards
N = N[:cards[0]] + [CARD] + N[cards[0]:]
cards = [i for i, l in enumerate(N) if 'class="round" href' in l]
assert len(cards) == 5, cards
drop = [i for i in cards if 'round-310.md' in N[i] and '<b>Round 310</b>' in N[i]]
assert len(drop) == 1, drop
del N[drop[0]]
cards = [i for i, l in enumerate(N) if 'class="round" href' in l]
assert len(cards) == 4, cards
order = [N[i] for i in cards]
for k, want in enumerate(('Round 314', 'Round 313', 'Round 312', 'Round 311')):
    assert '<b>' + want + '</b>' in order[k], (k, want)
new_n = '\n'.join(N)

# ---------- index.html ----------
IDX = ROOT / 'index.html'
I = IDX.read_text(encoding='utf-8').split('\n')
lat = [i for i, l in enumerate(I) if l.lstrip().startswith('<b>Latest:</b>')]
assert len(lat) == 1, lat
p = lat[0]
seg = I[p]
assert seg.count('另记：插卡是 insert，不是赋值，断言写应有几张。') == 1
R314S = (" 再记 R314：索引两页接上第 313 行、到 109,667 / 120,954（<code>c5332dc</code>）；"
    "站点三页一笔到 96,368 / 21,904 / 36,903（<code>d85a36e</code>），now 只长了 9 字节；"
    "四份描述型台账分两支收口到 393,109（<code>bfece84</code> / <code>e65a123</code>），建档 3,120（<code>bd89f41</code>）。"
    "另记：根目录别按层数循环数，`.parent` 那一次已经算过了。")
I[p] = seg + R314S
fl = [i for i, l in enumerate(I) if '分轮记录见第 313 轮' in l]
assert len(fl) == 1, fl
f = fl[0]
assert I[f].count('round-313') == 2
I[f] = ("    分轮记录见第 314 轮 <a href=\"https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-314.md\">"
    "round-314</a>。")
new_i = '\n'.join(I)
assert new_i.count('round-314') >= 2

if os.environ.get('DRY'):
    print('dry', len(new_w.encode()), len(new_n.encode()), len(new_i.encode()))
    sys.exit(0)

MAP.write_text(new_w, encoding='utf-8')
NOW.write_text(new_n, encoding='utf-8')
IDX.write_text(new_i, encoding='utf-8')
print('done', len(new_w.encode()), len(new_n.encode()), len(new_i.encode()))
