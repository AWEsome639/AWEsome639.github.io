import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

mrow = ('<tr><td>342</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
        '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
        '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
        '<code>docs/rounds/round-342.md</code>、<code>docs/rounds/sums-audit.md</code>、'
        '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
        '<td>索引两页接上第 341 行、补记页到 147,280、主索引 153,952、份数句到三百零六份；'
        '站点三页一笔到 125,661 / 22,139 / 54,176，Now 四卡换 341–338、台账句到一百九十二条、'
        '十四万七千二百八十字节；四份描述型台账按逐页现量收口到十六页合计 439,910；'
        '建档 3,243；对账页表末补 R342 一行；两段表后句连着第二十一轮一起推（342 与 341），'
        '差一轮的缺口照旧挂着；「第 339 行是 Round 340 补的」两段各住一枚、链子重叠一段，'
        '一次全页替换会把串尾改乱</td></tr>')

m = MAP.read_text()
assert m.endswith('\n')
assert len(m.encode()) == 125661, len(m.encode())
ML = m.split('\n')
assert len(ML) == 600, len(ML)
p = [k for k, l in enumerate(ML) if l.startswith('<tr><td>341</td>')]
assert len(p) == 1, p
r = p[0]
assert ML[r + 1] == '    </table>', repr(ML[r + 1])
ML.insert(r + 1, mrow)
# 两段表后句：按行号分开改
a, b = r + 3, r + 4
assert ML[a].startswith('    <p style="margin-top:14px">表已排到第 341 行'), ML[a][:60]
assert ML[b].startswith('    <p style="margin-top:14px">表已排到第 340 行'), ML[b][:60]
assert ML[a].count('第 340 行是 Round 341 补的，') == 1
assert ML[b].count('第 339 行是 Round 340 补的，') == 1
ML[a] = ML[a].replace('表已排到第 341 行', '表已排到第 342 行')
ML[a] = ML[a].replace('落点与一句话都取自', '第 342 行是 Round 343 补的，落点与一句话都取自')
ML[b] = ML[b].replace('表已排到第 340 行', '表已排到第 341 行')
ML[b] = ML[b].replace('落点与一句话都取自', '第 341 行是 Round 342 补的，落点与一句话都取自')
assert ML[a].count('第 341 行是 Round 342 补的') == 1 and ML[a].count('第 342 行是 Round 343 补的') == 1
assert ML[b].count('第 339 行是 Round 340 补的') == 1 and ML[b].count('第 341 行是 Round 342 补的') == 1
m_out = '\n'.join(ML)
assert m_out.count('<tr><td>342</td>') == 1
print('map', 125661, '->', len(m_out.encode()), 'row', len(mrow.encode()))

card = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
        'round-342.md"><b>Round 342</b>\u3000索引两页接上第 341 行、份数句到三百零六份'
        '（<code>77d052f</code>）；站点三页一笔到 125,661 / 22,139 / 54,176（<code>017b41e</code>）；'
        '四份描述型台账按现量收口到 439,910（<code>e0d2d69</code> / <code>c1309dd</code>）；'
        '建档 3,243（<code>a20d129</code>）与对账页表末一行（<code>7aa713d</code>）；'
        'map 两段表后句里那句两段各住一枚，须按行号分开改。</li>')

n = NOW.read_text()
assert n.endswith('\n')
assert len(n.encode()) == 22139, len(n.encode())
NL = n.split('\n')
assert len(NL) == 227, len(NL)
L95 = NL[95]
assert 'round-341.md' in L95 and '三百零六份' in L95 and '一百九十二条' in L95
assert '十四万七千二百八十字节' in L95 and '第 341 行' in L95
new95 = (L95.replace('round-341.md', 'round-342.md')
             .replace('共三百零六份', '共三百零七份')
             .replace('一百九十二条', '一百九十三条')
             .replace('十四万七千二百八十字节', '十四万八千四百零九字节')
             .replace('第 341 行', '第 342 行'))
assert new95 != L95 and 'round-342.md' in new95 and '第 342 行' in new95
NL[95] = new95
loc = [(k, l) for k, l in enumerate(NL) if l.strip() == '<ul class="now">']
assert len(loc) == 3, loc
c = loc[1][0]
NL.insert(c + 1, card)
NL = [l for l in NL if not l.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-338.md"')]
loc2 = [(k, l) for k, l in enumerate(NL) if l.strip() == '<ul class="now">']
c2 = loc2[1][0]
cards = [l for l in NL[c2 + 1:c2 + 6] if 'class="round"' in l]
assert len(cards) == 4, len(cards)
order = [l.split('rounds/')[1][:9] for l in cards]
assert order == ['round-342', 'round-341', 'round-340', 'round-339'], order
n_out = '\n'.join(NL)
assert n_out.count('>Round 342</b>') == 1
print('now', 22139, '->', len(n_out.encode()), 'card', len(card.encode()), 'li', len(new95.encode()))

i = IDX.read_text()
assert i.endswith('\n')
assert len(i.encode()) == 54176, len(i.encode())
IL = i.split('\n')
assert len(IL) == 328, len(IL)
assert IL[126].endswith('落笔前先现量。'), IL[126][-20:]
PARA = (' R342 站点一笔（<code>017b41e</code>）：map 接上第 341 行、到 125,661，'
        '两段表后句一起推到 341 与 340，now 四卡换 341–338、到 22,139，'
        '首页 <code>Latest</code> 补 R341 一段、到 54,176，十六页合计 439,910；'
        '主页索引两页接上第 341 行、到 147,280 与 153,952（<code>77d052f</code>）；'
        '四份描述型台账按现量口径分两支收口（<code>e0d2d69</code> / <code>c1309dd</code>），'
        '建档 3,243（<code>a20d129</code>），另在对账页表末补 R342 一行（<code>7aa713d</code>）。'
        '另记：map 两段表后句里同一句链尾两段各住一枚、链子重叠一段，须按行号分开改；'
        'now 台账句换字数时少一个汉字，靠页面总账对回去。')
IL[126] = IL[126] + PARA
assert IL[126].count('R342 站点一笔') == 1
assert IL[128].startswith('    分轮记录见第 341 轮 ')
IL[128] = ('    分轮记录见第 342 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/'
           'docs/rounds/round-342.md">round-342</a>。')
assert IL[128].count('round-342') == 2
i_out = '\n'.join(IL)
assert i_out.count('round-341') == 0, i_out.count('round-341')
print('index', 54176, '->', len(i_out.encode()), 'line128', len(IL[128].encode()))
print('three pages', 125661 + 22139 + 54176, '->', len(m_out.encode()) + len(n_out.encode()) + len(i_out.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(m_out)
NOW.write_text(n_out)
IDX.write_text(i_out)
