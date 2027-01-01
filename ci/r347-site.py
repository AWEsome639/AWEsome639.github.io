import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MROW = ('<tr><td>346</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
        '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
        '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
        '<code>docs/rounds/round-346.md</code>、<code>docs/rounds/sums-audit.md</code>、'
        '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
        '<td>索引两页接上第 345 行、补记页到 152,244、主索引 158,689、份数句到三百一十一份；'
        '站点三页一笔到 130,035 / 22,079 / 56,853，Now 四卡换 345–342、台账句到一百九十六条、'
        '十五万二千二百四十四字节；四份描述型台账按逐页现量收口到十六页合计 446,901；建档 3,514；'
        '对账页表末补 R346 一行；两段表后句连着第二十五轮一起推（346 与 345）；'
        '这一轮四处坑：补记页行宽又长四十九字节、两段表后句尾锚同句、台账句反而长一个汉字、'
        '三百一十份在主索引住两枚</td></tr>')

CARD = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
        'round-346.md"><b>Round 346</b>\u3000索引两页接上第 345 行、份数句到三百一十份'
        '（<code>15bc61b</code>）；站点三页一笔到 130,035 / 22,079 / 56,853（<code>6dadc28</code>）；'
        '四份描述型台账按现量收口到 446,901（<code>0520c51</code> / <code>d89fda0</code>）；'
        '建档 3,514（<code>b6054d5</code>）与对账页表末一行（<code>4a748e4</code>）；'
        '补记页那行又长了四十九字节、行宽须现量。</li>')

LEDGER = ('      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，'
          '现写到 <code>round-346.md</code>（R36 起共三百一十一份），另有一份主索引和一份 153 起的补记'
          '（一百九十七条、十五万三千六百零二字节，已排到第 346 行）；'
          '主台账从 Round 1 记到 Round 35，拆分计划已经写在索引的末尾。</span></li>')

SEG = (' Round 346 六笔数据、两仓：索引两页接上第 345 行、到 152,244 与 158,689（<code>15bc61b</code>）；'
       '站点三页一笔到 130,035 / 22,079 / 56,853（<code>6dadc28</code>）；'
       '四份描述型台账按现量口径分两支收口到 446,901（<code>0520c51</code> / <code>d89fda0</code>），'
       '建档 3,514（<code>b6054d5</code>），另在对账页表末补 R346 一行（<code>4a748e4</code>）。'
       '另记：补记页那行又长四十九字节，行宽须现量；map 两段表后句尾锚仍同句、按行号分开改后各验一枚；'
       'now 台账句这回反过来长了一个汉字，净短七里有三字节出自它；'
       '「三百一十份」在主索引住两枚、补记页那行还住一枚。')

LAST = ('    分轮记录见第 346 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/'
        'rounds/round-346.md">round-346</a>。')

m = (ROOT / 'map.html').read_text()
assert m.endswith('\n')
assert len(m.encode()) == 130035, len(m.encode())
assert m.count('<tr><td>346</td>') == 0
assert sum(1 for l in m.split('\n') if l.startswith('<tr><td>')) == 233
assert m.count('<tr><td>') == 357
M = m.split('\n')
p = [k for k, l in enumerate(M) if l.startswith('<tr><td>345</td>')][0]
assert M[p + 1] == '    </table>'
M.insert(p + 1, MROW)
s1 = [k for k, l in enumerate(M) if l.startswith('    <p style="margin-top:14px">表已排到第')]
assert len(s1) == 2, s1
a, b = s1
assert M[a].startswith('    <p style="margin-top:14px">表已排到第 345 行')
assert M[b].startswith('    <p style="margin-top:14px">表已排到第 344 行')
assert M[a].count('，第 345 行是 Round 346 补的，落点与一句话都取自') == 1
assert M[b].count('，第 344 行是 Round 345 补的，落点与一句话都取自') == 1
M[a] = M[a].replace('表已排到第 345 行', '表已排到第 346 行', 1)
M[a] = M[a].replace('，第 345 行是 Round 346 补的，落点与一句话都取自',
                    '，第 345 行是 Round 346 补的，第 346 行是 Round 347 补的，落点与一句话都取自', 1)
M[b] = M[b].replace('表已排到第 344 行', '表已排到第 345 行', 1)
M[b] = M[b].replace('，第 344 行是 Round 345 补的，落点与一句话都取自',
                    '，第 344 行是 Round 345 补的，第 345 行是 Round 346 补的，落点与一句话都取自', 1)
m2 = '\n'.join(M)
assert m2.count('<tr><td>346</td>') == 1
assert sum(1 for l in m2.split('\n') if l.startswith('<tr><td>')) == 234
assert m2.count('<tr><td>') == 358
assert m2.count('表已排到第 346 行') == 1
assert m2.count('表已排到第 345 行') == 1
assert m2.count('落点与一句话都取自') == 2

n = (ROOT / 'now.html').read_text()
assert n.endswith('\n')
assert len(n.encode()) == 22079, len(n.encode())
assert n.count('round-346.md') == 0
N = n.split('\n')
assert N[95] == ('      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，'
          '现写到 <code>round-345.md</code>（R36 起共三百一十份），另有一份主索引和一份 153 起的补记'
          '（一百九十六条、十五万二千二百四十四字节，已排到第 345 行）；'
          '主台账从 Round 1 记到 Round 35，拆分计划已经写在索引的末尾。</span></li>'), N[95][:80]
u = [k for k, l in enumerate(N) if l.strip() == '<ul class="now">']
assert len(u) == 3, u
N[95] = LEDGER
c = u[1]
assert N[c].strip() == '<ul class="now">'
assert N[c + 1].count('round-345.md') == 1 and N[c + 1].startswith('<li><a class="round"')
N.insert(c + 1, CARD)
assert N[c + 5].count('round-342.md') == 1
del N[c + 5]
n2 = '\n'.join(N)
cards = [l for l in N if l.startswith('<li><a class="round"')]
assert len(cards) == 4, len(cards)
assert [x.split('rounds/')[1][:9] for x in cards] == ['round-346', 'round-345', 'round-344', 'round-343']
assert n2.count('round-346.md') == 2
assert n2.count('round-342.md') == 0

i = (ROOT / 'index.html').read_text()
assert i.endswith('\n')
assert len(i.encode()) == 56853, len(i.encode())
assert i.count('round-346') == 0
I = i.split('\n')
assert len(I) == 328, len(I)
assert I[126].startswith('    <b>Latest:</b> ')
assert I[126].endswith('按两枚写会红。')
I[126] = I[126] + SEG
assert I[128].startswith('    分轮记录见第 345 轮 ') and I[128].endswith('>round-345</a>。')
assert I[127] == ('    十六页的正文都还在，<a href="https://github.com/AWEsome639/'
                  'AWEsome639.github.io/blob/main/sitemap.xml">sitemap</a> 已收录全部。')
I[128] = LAST
i2 = '\n'.join(I)
assert i2.count('round-346') == 2
assert i2.count('round-345') == 0
assert len(i2.split('\n')) == 328

print('map', 130035, '->', len(m2.encode()), 'row', len(MROW.encode()))
print('now', 22079, '->', len(n2.encode()), 'card', len(CARD.encode()), 'ledger', len(LEDGER.encode()))
print('index', 56853, '->', len(i2.encode()), 'seg', len(SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

(ROOT / 'map.html').write_text(m2)
(ROOT / 'now.html').write_text(n2)
(ROOT / 'index.html').write_text(i2)
