import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

MROW = ('<tr><td>344</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
        '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
        '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
        '<code>docs/rounds/round-344.md</code>、<code>docs/rounds/sums-audit.md</code>、'
        '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code>'
        '</td><td>索引两页接上第 343 行、补记页到 149,641、主索引 156,379、份数句到三百零八份；'
        '站点三页一笔到 127,868 / 22,137 / 55,568，Now 四卡换 343–340、'
        '台账句到一百九十四条、十四万九千六百四十一字节；四份描述型台账按逐页现量收口到十六页合计 443,507；'
        '建档 3,835；对账页表末补 R344 一行；两段表后句连着第二十三轮一起推（344 与 343）；'
        '这一轮四处坑：补记页行宽须现量、两段表后句尾锚同句、台账句多一个汉字、新合计各住两枚</td></tr>')

CARD = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-344.md">'
        '<b>Round 344</b>\u3000索引两页接上第 343 行、份数句到三百零八份（<code>cfc06da</code>）；'
        '站点三页一笔到 127,868 / 22,137 / 55,568（<code>edb4237</code>）；'
        '四份描述型台账按现量收口到 443,507（<code>47ba396</code> / <code>b4d4035</code>）；'
        '建档 3,835（<code>c0ce4a7</code>）与对账页表末一行（<code>76ba273</code>）；'
        '补记页那行比上一轮长了两百字节、行宽须现量。</li>')

SEG = (' Round 344 六笔数据：索引两页接上第 343 行、到 149,641 与 156,379（<code>cfc06da</code>）；'
       '站点三页一笔到 127,868 / 22,137 / 55,568（<code>edb4237</code>）；'
       '四份描述型台账按现量口径分两支收口到 443,507（<code>47ba396</code> / <code>b4d4035</code>），'
       '建档 3,835（<code>c0ce4a7</code>），另在对账页表末补 R344 一行（<code>76ba273</code>）。'
       '另记：补记页那行比上一轮长了两百字节，行宽须现量；'
       'map 两段表后句尾锚同句，按行号分开改后各验一枚；now 台账句换的那个数少一个汉字。')

s = MAP.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 127868, len(s.encode())
L = s.split('\n')
assert len(L) == 602
assert sum(1 for l in L if l.startswith('<tr><td>')) == 231
assert s.count('<tr><td>') == 355
assert s.count('<table') == 4 and s.count('</table') == 4
assert L[520].startswith('<tr><td>343</td>')
assert L[521] == '    </table>'
assert L[522].startswith('    <p style="margin-top:14px">表已排到第 343 行')
assert L[523].startswith('    <p style="margin-top:14px">表已排到第 342 行')
assert s.count('第 343 行是 Round 344 补的，落点与一句话都取自') == 1
assert s.count('第 342 行是 Round 343 补的，落点与一句话都取自') == 1

a = L[522]
a = a.replace('表已排到第 343 行', '表已排到第 344 行')
a = a.replace('第 343 行是 Round 344 补的，落点与一句话都取自',
              '第 343 行是 Round 344 补的，第 344 行是 Round 345 补的，落点与一句话都取自')
assert a.count('第 344 行是 Round 345 补的') == 1
assert a.endswith('里。</p>')
L[522] = a

b = L[523]
b = b.replace('表已排到第 342 行', '表已排到第 343 行')
b = b.replace('第 342 行是 Round 343 补的，落点与一句话都取自',
              '第 342 行是 Round 343 补的，第 343 行是 Round 344 补的，落点与一句话都取自')
assert b.count('第 343 行是 Round 344 补的') == 1
assert b.endswith('里。</p>')
L[523] = b

L.insert(521, MROW)
out = '\n'.join(L)
assert out.endswith('\n')
assert out.count('<tr><td>') == 356
assert sum(1 for l in out.split('\n') if l.startswith('<tr><td>')) == 232
assert out.count('表已排到第 344 行') == 1
assert out.count('表已排到第 343 行') == 1
assert out.count('第 344 行是 Round 345 补的') == 1
assert out.count('第 343 行是 Round 344 补的') == 2
assert out.count('443,507') == 1
print('map', 127868, '->', len(out.encode()), 'row', len(MROW.encode()))

t = NOW.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 22137, len(t.encode())
N = t.split('\n')
assert len(N) == 227
assert N[95].startswith('      <li><b>台账</b><span>')
assert len(N[95].encode()) == 406
c = N[95]
for old, new in [('round-343.md', 'round-344.md'), ('三百零八份', '三百零九份'),
                 ('一百九十四条', '一百九十五条'),
                 ('十四万九千六百四十一字节', '十五万零九百一十八字节'),
                 ('第 343 行', '第 344 行')]:
    assert c.count(old) == 1, old
    c = c.replace(old, new)
assert c.count('round-344.md') == 1 and c.count('三百零九份') == 1
assert c.count('十五万零九百一十八字节') == 1 and c.count('第 344 行') == 1
N[95] = c

cards = [k for k, l in enumerate(N) if l.startswith('<li><a class="round" href=')]
assert cards == [106, 107, 108, 109], cards
assert 'round-340.md' in N[109]
N.insert(cards[0], CARD)
dead = [k for k, l in enumerate(N) if l.startswith('<li><a class="round" href=') and 'round-340.md' in l]
assert len(dead) == 1, dead
del N[dead[0]]
ck = [k for k, l in enumerate(N) if l.startswith('<li><a class="round" href=')]
assert len(ck) == 4, ck
order = [N[k].split('rounds/')[1][:9] for k in ck]
assert order == ['round-344', 'round-343', 'round-342', 'round-341'], order
out2 = '\n'.join(N)
assert out2.endswith('\n')
assert out2.count('round-344.md') == 2
assert out2.count('round-340.md') == 0
assert out2.count('443,507') == 1
print('now', 22137, '->', len(out2.encode()), 'card', len(CARD.encode()))

u = IDX.read_text()
assert u.endswith('\n')
assert len(u.encode()) == 55568, len(u.encode())
M = u.split('\n')
assert len(M) == 328
assert M[126].startswith('    <b>Latest:</b> ')
assert M[126].endswith('须将推送版取回、在干净克隆上重跑一遍。')
assert M[128].startswith('    分轮记录见第 343 轮 ')
assert len(M[128].encode()) == 133
assert M[126].count('（<code>76ba273</code>）') == 0
M[126] = M[126] + SEG
assert M[126].count('（<code>76ba273</code>）') == 1
w = M[128]
assert w.count('第 343 轮') == 1
w = w.replace('第 343 轮', '第 344 轮')
assert w.count('round-343') == 2, w.count('round-343')
w = w.replace('round-343', 'round-344')
assert w.count('round-344') == 2 and w.count('round-343') == 0
assert w.count('第 344 轮') == 1
M[128] = w
out3 = '\n'.join(M)
assert out3.endswith('\n')
assert out3.count('443,507') == 1
assert out3.count('round-344') == 2
print('index', 55568, '->', len(out3.encode()), 'seg', len(SEG.encode()))

print('pages total', len(out.encode()) + len(out2.encode()) + len(out3.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(out)
NOW.write_text(out2)
IDX.write_text(out3)
