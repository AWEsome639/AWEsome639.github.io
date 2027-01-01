import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------- 1. map.html ----------
PM = ROOT / 'map.html'
MROW = ('<tr><td>349</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
        '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
        '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-349.md</code>、<code>docs/rounds/sums-audit.md</code>、'
        '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
        '<td>索引两页接上第 348 行、补记页到 156,279、主索引到 162,419、份数句到三百一十三份；'
        '站点三页一笔到 133,373 / 22,072 / 58,972，Now 四卡换 348–345、台账句到一百九十九条、十五万六千二百七十九字节；'
        '四份描述型台账按逐页现量收口到十六页合计 452,351；建档 4,284；对账页表末补 R349 一行；'
        '两段表后句连着第二十八轮一起推（348 与 347）；这一轮四处坑：份数句改完仍住三枚、首页旧短号在两段之外零命中、'
        '两份台账里旧合计各带一枚、短链合计住两处</td></tr>')

m = PM.read_text()
assert m.endswith('\n')
assert len(m.encode()) == 133373, len(m.encode())
assert m.count('<tr><td>') == 360 and sum(1 for l in m.split('\n') if l.startswith('<tr><td>')) == 236
M = m.split('\n')
i = [k for k, l in enumerate(M) if l.startswith('<tr><td>348</td>')]
assert len(i) == 1, i
i = i[0]
assert M[i + 1] == '    </table>'
M.insert(i + 1, MROW)
pm = [k for k, l in enumerate(M) if l.startswith('    <p style="margin-top:14px">表已排到第')]
assert len(pm) == 2, pm
a, b = pm
assert '表已排到第 348 行' in M[a] and '第 348 行是 Round 349 补的，' in M[a]
assert '表已排到第 347 行' in M[b] and '第 347 行是 Round 348 补的，' in M[b]
M[a] = M[a].replace('表已排到第 348 行', '表已排到第 349 行', 1).replace(
    '第 348 行是 Round 349 补的，', '第 348 行是 Round 349 补的，第 349 行是 Round 350 补的，', 1)
M[b] = M[b].replace('表已排到第 347 行', '表已排到第 348 行', 1).replace(
    '第 347 行是 Round 348 补的，', '第 347 行是 Round 348 补的，第 348 行是 Round 349 补的，', 1)
m1 = '\n'.join(M)
assert m1.count('<tr><td>') == 361 and sum(1 for l in m1.split('\n') if l.startswith('<tr><td>')) == 237
assert m1.count('表已排到第 349 行') == 1 and m1.count('表已排到第 348 行') == 1
assert m1.count('第 349 行是 Round 350 补的') == 1 and m1.count('第 348 行是 Round 349 补的') == 2
assert m1.count('<tr><td>349</td>') == 1
print('map', 133373, '->', len(m1.encode()), 'row', len(MROW.encode()))

# ---------- 2. now.html ----------
PN = ROOT / 'now.html'
CARD = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-349.md">'
        '<b>Round 349</b>\u3000索引两页接上第 348 行、份数句到三百一十三份（<code>e073e95</code>）；'
        '站点三页一笔到 133,373 / 22,072 / 58,972（<code>75b1701</code>）；'
        '四份描述型台账按现量收口到 452,351（<code>10d6d03</code> / <code>28ebd83</code>）；'
        '建档 4,284（<code>b857267</code>）与对账页表末一行（<code>477a376</code>）；'
        '份数句改完仍住三枚，新表行里又写回旧份数。</li>')

n = PN.read_text()
assert n.endswith('\n')
assert len(n.encode()) == 22072, len(n.encode())
N = n.split('\n')
assert len(N) == 227
led = N[95]
assert len(led.encode()) == 409
assert led.count('round-348.md') == 1
for old, new in (('round-348.md', 'round-349.md'), ('三百一十三份', '三百一十四份'),
                 ('一百九十九条', '二百条'), ('十五万六千二百七十九字节', '十五万七千六百五十九字节'),
                 ('已排到第 348 行', '已排到第 349 行')):
    assert led.count(old) == 1, old
    led = led.replace(old, new)
N[95] = led
ul = [k for k, l in enumerate(N) if l.strip() == '<ul class="now">']
assert len(ul) == 3, ul
base = ul[1]
assert N[base + 1].startswith('<li><a class="round" href=')
N.insert(base + 1, CARD)
gone = [k for k, l in enumerate(N) if 'rounds/round-345.md' in l]
assert len(gone) == 1, gone
del N[gone[0]]
c = [k for k, l in enumerate(N) if l.strip() == '<ul class="now">'][1]
cards = N[c + 1:c + 5]
assert len(cards) == 4
assert [x.split('rounds/')[1][:9] for x in cards] == ['round-349', 'round-348', 'round-347', 'round-346'], [
    x.split('rounds/')[1][:9] for x in cards]
assert N[c + 5] == '    </ul>'
n1 = '\n'.join(N)
assert n1.count('round-349.md') == 2
assert n1.count('round-345.md') == 0
assert n1.count('三百一十四份') == 1
print('now', 22072, '->', len(n1.encode()), 'card', len(CARD.encode()), 'led', len(led.encode()))

# ---------- 3. index.html ----------
PI = ROOT / 'index.html'
SEG = (' Round 349 六笔数据、两仓：索引两页接上第 348 行、到 156,279 与 162,419（`e073e95`），份数句到三百一十三份；'
       '站点三页一笔到 133,373 / 22,072 / 58,972（`75b1701`），map 补第 348 行、两段表后句一起推到 348 与 347，now 四卡换 348–345；'
       '四份描述型台账按现量口径分两支收口到 452,351（`10d6d03` / `28ebd83`），建档 4,284（`b857267`），'
       '另在对账页表末补 R349 一行（`477a376`）。另记：份数句改完仍住三枚、新表行里又写回旧份数；'
       '首页旧短号在 `Latest` 那段零命中、两枚全在末行；短链合计在第二行与 §六 末段各住一枚，计数按二写。')

ix = PI.read_text()
assert ix.endswith('\n')
assert len(ix.encode()) == 58972, len(ix.encode())
I = ix.split('\n')
assert len(I) == 328
assert len(I[126].encode()) == 41349
assert I[126].endswith('「三百一十二份」在主索引住三枚。')
I[126] = I[126] + SEG
assert I[128] == '    分轮记录见第 348 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-348.md">round-348</a>。'
I[128] = (I[128].replace('第 348 轮', '第 349 轮')
          .replace('round-348.md">round-348<', 'round-349.md">round-349<'))
oi = ix.count('round-347')
assert oi == 0, oi
i1 = '\n'.join(I)
assert i1.count('round-349') == 2
assert i1.count('round-348') == 0
assert i1.count('第 349 轮') == 1
assert i1.endswith('\n')
print('index', 58972, '->', len(i1.encode()), 'seg', len(SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PM.write_text(m1)
PN.write_text(n1)
PI.write_text(i1)
