import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

MROW = ('<tr><td>343</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
        '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
        '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
        '<code>docs/rounds/round-343.md</code>、<code>docs/rounds/sums-audit.md</code>、'
        '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code>'
        '</td><td>索引两页接上第 342 行、补记页到 148,409、主索引 155,099、份数句到三百零七份；'
        '站点三页一笔到 126,759 / 22,125 / 54,907，Now 四卡换 342–339、'
        '台账句到一百九十三条、十四万八千四百零九字节；四份描述型台账按逐页现量收口到十六页合计 441,725；'
        '建档 3,421；对账页表末补 R343 一行；两段表后句连着第二十二轮一起推（343 与 342）；'
        '这一轮两处新鲜的坑：载荷里一串占位符落成十一字节空壳、字面全角空格被键入通道留成转义写法而落盘短三十七字节</td></tr>')

CARD = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-343.md">'
        '<b>Round 343</b>\u3000索引两页接上第 342 行、份数句到三百零七份（<code>457bc8c</code>）；'
        '站点三页一笔到 126,759 / 22,125 / 54,907（<code>1b11e62</code>）；'
        '四份描述型台账按现量收口到 441,725（<code>0eb174c</code> / <code>f75f145</code>）；'
        '建档 3,421（<code>abf4621</code>）与对账页表末一行（<code>456ee55</code>）；'
        '载荷里一串占位符落成空壳、字面全角空格被留成转义写法。</li>')

SEG = (' Round 343 六笔数据：索引两页接上第 342 行、到 148,409 与 155,099（<code>457bc8c</code>）；'
       '站点三页一笔到 126,759 / 22,125 / 54,907（<code>1b11e62</code>）；'
       '四份描述型台账按现量口径分两支收口到 441,725（<code>0eb174c</code> / <code>f75f145</code>），'
       '建档 3,421（<code>abf4621</code>），另在对账页表末补 R343 一行（<code>456ee55</code>）。'
       '另记：载荷里一串占位符落成十一字节空壳，须同路径补一笔正文；'
       '字面全角空格被键入通道留成转义写法，干跑数与本地全等而落盘短三十七字节，'
       '须将推送版取回、在干净克隆上重跑一遍。')

s = MAP.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 126759, len(s.encode())
L = s.split('\n')
assert len(L) == 601
assert L[519].startswith('<tr><td>342</td>')
assert L[520] == '    </table>'
assert L[521].startswith('    <p style="margin-top:14px">表已排到第 342 行')
assert L[522].startswith('    <p style="margin-top:14px">表已排到第 341 行')
assert s.count('<tr><td>') == 354
assert sum(1 for l in L if l.startswith('<tr><td>')) == 230
assert s.count('表已排到第 342 行') == 1
assert s.count('表已排到第 341 行') == 1
assert s.count('第 342 行是 Round 343 补的，落点与一句话都取自') == 1
assert s.count('第 341 行是 Round 342 补的，落点与一句话都取自') == 1

a = L[521]
a = a.replace('表已排到第 342 行', '表已排到第 343 行')
a = a.replace('第 342 行是 Round 343 补的，落点与一句话都取自',
              '第 342 行是 Round 343 补的，第 343 行是 Round 344 补的，落点与一句话都取自')
assert a.count('第 343 行是 Round 344 补的') == 1
assert a.endswith('里。</p>')
L[521] = a

b = L[522]
b = b.replace('表已排到第 341 行', '表已排到第 342 行')
b = b.replace('第 341 行是 Round 342 补的，落点与一句话都取自',
              '第 341 行是 Round 342 补的，第 342 行是 Round 343 补的，落点与一句话都取自')
assert b.count('第 342 行是 Round 343 补的') == 1
assert b.endswith('里。</p>')
L[522] = b

assert s.count('| 343 |') == 0
L.insert(520, MROW)
out = '\n'.join(L)
assert out.endswith('\n')
assert out.count('<tr><td>') == 355
assert sum(1 for l in out.split('\n') if l.startswith('<tr><td>')) == 231
assert out.count('表已排到第 343 行') == 1
assert out.count('表已排到第 342 行') == 1
assert out.count('第 343 行是 Round 344 补的') == 1
assert out.count('第 342 行是 Round 343 补的') == 2
assert out.count('441,725') == 1
print('map', 126759, '->', len(out.encode()), 'row', len(MROW.encode()))

t = NOW.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 22125, len(t.encode())
N = t.split('\n')
assert len(N) == 227
assert N[95].startswith('      <li><b>台账</b><span>')
assert len(N[95].encode()) == 403
c = N[95]
for old, new in [('round-342.md', 'round-343.md'), ('三百零七份', '三百零八份'),
                 ('一百九十三条', '一百九十四条'), ('十四万八千四百零九字节', '十四万九千六百四十一字节'),
                 ('第 342 行', '第 343 行')]:
    assert c.count(old) == 1, old
    c = c.replace(old, new)
assert c.count('round-343.md') == 1 and c.count('三百零八份') == 1
assert c.count('十四万九千六百四十一字节') == 1 and c.count('第 343 行') == 1
N[95] = c

cards = [k for k, l in enumerate(N) if l.startswith('<li><a class="round" href=')]
assert cards == [106, 107, 108, 109], cards
N.insert(cards[0], CARD)
dead = [k for k, l in enumerate(N) if l.startswith('<li><a class="round" href=') and 'round-339.md' in l]
assert len(dead) == 1, dead
del N[dead[0]]
ck = [k for k, l in enumerate(N) if l.startswith('<li><a class="round" href=')]
assert len(ck) == 4, ck
order = [N[k].split('rounds/')[1][:9] for k in ck]
assert order == ['round-343', 'round-342', 'round-341', 'round-340'], order
out2 = '\n'.join(N)
assert out2.endswith('\n')
assert out2.count('round-343.md') == 2, out2.count('round-343.md')
assert out2.count('round-339.md') == 0
assert out2.count('441,725') == 1
print('now', 22125, '->', len(out2.encode()), 'card', len(CARD.encode()))

u = IDX.read_text()
assert u.endswith('\n')
assert len(u.encode()) == 54907, len(u.encode())
M = u.split('\n')
assert len(M) == 328
assert M[126].startswith('    <b>Latest:</b> ')
assert M[126].endswith('靠页面总账对回去。')
assert M[128].startswith('    分轮记录见第 342 轮 ')
assert len(M[128].encode()) == 133
assert M[126].count('（<code>456ee55</code>）') == 0
M[126] = M[126] + SEG
assert M[126].count('（<code>456ee55</code>）') == 1
w = M[128]
assert w.count('第 342 轮') == 1
w = w.replace('第 342 轮', '第 343 轮')
assert w.count('round-342') == 2, w.count('round-342')
w = w.replace('round-342', 'round-343')
assert w.count('round-343') == 2 and w.count('round-342') == 0
assert w.count('第 343 轮') == 1
M[128] = w
out3 = '\n'.join(M)
assert out3.endswith('\n')
assert out3.count('441,725') == 1
assert out3.count('round-343') == 2
print('index', 54907, '->', len(out3.encode()), 'seg', len(SEG.encode()))

print('pages total', len(out.encode()) + len(out2.encode()) + len(out3.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(out)
NOW.write_text(out2)
IDX.write_text(out3)
