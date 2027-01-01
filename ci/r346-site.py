import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

MROW = ('<tr><td>345</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
        '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
        '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
        '<code>docs/rounds/round-345.md</code>、<code>docs/rounds/sums-audit.md</code>、'
        '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
        '<td>索引两页接上第 344 行、补记页到 150,918、主索引 157,529、份数句到三百一十份；'
        '站点三页一笔到 128,947 / 22,086 / 56,165，Now 四卡换 344–341、台账句到一百九十五条、'
        '十五万零九百一十八字节；四份描述型台账按逐页现量收口到十六页合计 445,132；建档 3,609；'
        '对账页表末补 R345 一行；两段表后句连着第二十四轮一起推（345 与 344）；'
        '这一轮四处坑：补记页行宽须现量、两段表后句尾锚同句、台账句反而短一个汉字、三百零九份只住一枚</td></tr>')

CARD = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-345.md">'
        '<b>Round 345</b>\u3000索引两页接上第 344 行、份数句到三百零九份（<code>3c3f031</code>）；'
        '站点三页一笔到 128,947 / 22,086 / 56,165（<code>e313d4c</code>）；'
        '四份描述型台账按现量收口到 445,132（<code>4df3105</code> / <code>2a98017</code>）；'
        '建档 3,609（<code>3f308a2</code>）与对账页表末一行（<code>871f831</code>）；'
        '补记页那行又长了四十五字节、行宽须现量。</li>')

LEDGER = ('      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，'
          '现写到 <code>round-345.md</code>（R36 起共三百一十份），另有一份主索引和一份 153 起的补记'
          '（一百九十六条、十五万二千二百四十四字节，已排到第 345 行）；'
          '主台账从 Round 1 记到 Round 35，拆分计划已经写在索引的末尾。</span></li>')

SEG = (' Round 345 六笔数据：索引两页接上第 344 行、到 150,918 与 157,529（<code>3c3f031</code>）；'
       '站点三页一笔到 128,947 / 22,086 / 56,165（<code>e313d4c</code>）；'
       '四份描述型台账按现量口径分两支收口到 445,132（<code>4df3105</code> / <code>2a98017</code>），'
       '建档 3,609（<code>3f308a2</code>），另在对账页表末补 R345 一行（<code>871f831</code>）。'
       '另记：补记页那行又长四十五字节，行宽须现量；map 两段表后句尾锚仍同句、按行号分开改后各验一枚；'
       'now 台账句这回反而短了一个汉字，净短 51 里有三字节出自它；主索引新的份数句只住一枚，按两枚写会红。')

# --- map.html ---
m = MAP.read_text()
assert m.endswith('\n')
assert len(m.encode()) == 128947, len(m.encode())
assert m.count('表已排到第 345 行') == 0
M = m.split('\n')
k = [i for i, l in enumerate(M) if l.startswith('<tr><td>344</td>')]
assert len(k) == 1, k
k = k[0]
assert M[k + 1] == '    </table>'
M.insert(k + 1, MROW)
p = [i for i, l in enumerate(M) if l.startswith('    <p style="margin-top:14px">表已排到第')]
assert len(p) == 2, p
a, b = p
assert '表已排到第 344 行' in M[a]
assert '表已排到第 343 行' in M[b]
assert M[a].count('第 344 行是 Round 345 补的，落点与一句话都取自') == 1
assert M[b].count('第 343 行是 Round 344 补的，落点与一句话都取自') == 1
M[a] = M[a].replace('表已排到第 344 行', '表已排到第 345 行')
M[a] = M[a].replace('第 344 行是 Round 345 补的，落点与一句话都取自',
                    '第 344 行是 Round 345 补的，第 345 行是 Round 346 补的，落点与一句话都取自')
M[b] = M[b].replace('表已排到第 343 行', '表已排到第 344 行')
M[b] = M[b].replace('第 343 行是 Round 344 补的，落点与一句话都取自',
                    '第 343 行是 Round 344 补的，第 344 行是 Round 345 补的，落点与一句话都取自')
m2 = '\n'.join(M)
assert m2.count('表已排到第 345 行') == 1
assert m2.count('表已排到第 344 行') == 1
assert m2.count('第 345 行是 Round 346 补的，落点与一句话都取自') == 1
assert m2.count('第 344 行是 Round 345 补的，落点与一句话都取自') == 1
assert m2.count('<tr><td>345</td>') == 1
assert m2.endswith('\n')

# --- now.html ---
n = NOW.read_text()
assert n.endswith('\n')
assert len(n.encode()) == 22086, len(n.encode())
N = n.split('\n')
u = [i for i, l in enumerate(N) if l.strip() == '<ul class="now">']
assert len(u) == 3, u
assert N[u[1] + 1].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-344.md">')
N.insert(u[1] + 1, CARD)
N = [l for l in N if not ('docs/rounds/round-341.md' in l and l.startswith('<li><a class="round" href='))]
c = [i for i, l in enumerate(N) if l.strip() == '<ul class="now">']
cards = [N[c[1] + d] for d in range(1, 5)]
order = [x.split('rounds/')[1][:9] for x in cards]
assert order == ['round-345', 'round-344', 'round-343', 'round-342'], order
g = [i for i, l in enumerate(N) if l.startswith('      <li><b>台账</b><span>')]
assert len(g) == 1, g
assert 'round-344.md' in N[g[0]]
N[g[0]] = LEDGER
n2 = '\n'.join(N)
assert n2.count('round-345.md') == 2
assert n2.count('三百一十份') == 1
assert n2.endswith('\n')

# --- index.html ---
i0 = IDX.read_text()
assert i0.endswith('\n')
assert len(i0.encode()) == 56165, len(i0.encode())
I = i0.split('\n')
q = [i for i, l in enumerate(I) if l.startswith('    <b>Latest:</b> ')]
assert len(q) == 1, q
q = q[0]
assert I[q].count('now 台账句换的那个数少一个汉字。') == 1
I[q] = I[q] + SEG
t = [i for i, l in enumerate(I) if l.startswith('    分轮记录见第 344 轮 ')]
assert len(t) == 1, t
t = t[0]
assert 'round-344' in I[t]
I[t] = I[t].replace('第 344 轮', '第 345 轮').replace('round-344', 'round-345')
i2 = '\n'.join(I)
assert 'round-344' not in i2
assert i2.count('round-345') == 2
assert i2.count('第 345 轮') == 1
assert i2.endswith('\n')

sizes = {'map': len(m2.encode()), 'now': len(n2.encode()), 'index': len(i2.encode())}
print('map', 128947, '->', sizes['map'], 'row', len(MROW.encode()))
print('now', 22086, '->', sizes['now'], 'card', len(CARD.encode()), 'ledger', len(LEDGER.encode()))
print('index', 56165, '->', sizes['index'], 'seg', len(SEG.encode()))
print('three', 207198, '->', sum(sizes.values()))
print('sixteen', 445132, '->', 445132 - 207198 + sum(sizes.values()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(m2)
NOW.write_text(n2)
IDX.write_text(i2)
