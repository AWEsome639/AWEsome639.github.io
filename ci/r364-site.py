# Round 364 site payload: map + now + index
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT

ROW361 = (
    "<tr><td>361</td><td><code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、"
    "<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、"
    "<code>docs/rounds/round-363.md</code>、<code>docs/ci/</code></td><td>"
    "这一轮不接新行，专补上一轮欠下的三笔台账：核对单到 110,463、短链总账到 68,352、"
    "阅读地图到 110,802、导航审计到 64,677、对账页到 6,088（表体插 R362 一行）；"
    "两支载荷加一支 runner、五文件一笔落库（<code>5451570</code>）；建档 3,436（<code>6414c3d</code>）；"
    "十六页合计仍 472,816，站点三页这一轮未动</td></tr>"
)

CARD361 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-363.md">'
    "<b>Round 363</b>　专补上一轮欠下的三笔台账：核对单到 110,463（<code>c571c76</code>）、"
    "短链总账到 68,352、阅读地图到 110,802、导航审计到 64,677、对账页到 6,088，"
    "五文件一笔落库（<code>5451570</code>）；建档 3,436（<code>6414c3d</code>）。"
    "新拼法是两载荷推上后只推一支 runner 顺序跑两个脚本，避开同分支 push 的非快进竞争。</li>"
)

SEG = (
    " Round 363 专治上一轮欠下的三笔台账：核对单到 110,463（<code>c571c76</code>）、短链总账到 68,352、"
    "阅读地图到 110,802、导航审计到 64,677、对账页到 6,088，五文件一笔落库（<code>5451570</code>）；"
    "建档 3,436（<code>6414c3d</code>）。新拼法是两载荷推上后只推一支 runner 顺序跑两个脚本。"
)

# --- map.html ---------------------------------------------------------
mp = SITE / 'map.html'
M = mp.read_text().split('\n')
assert M[537].startswith('<tr><td>360</td>'), M[537][:20]
assert M[538] == '    </table>', repr(M[538])
M = M[:538] + [ROW361] + M[538:]

assert M[540].startswith('    <p style="margin-top:14px">表已排到第 360 行'), M[540][:60]
M[540] = M[540].replace('表已排到第 360 行', '表已排到第 361 行', 1)
old539 = '第 360 行是 Round 362 补的，落点'
assert M[540].count(old539) == 1, M[540].count(old539)
M[540] = M[540].replace(old539, '第 361 行是 Round 364 补的，第 360 行是 Round 362 补的，落点')

assert M[541].startswith('    <p style="margin-top:14px">表已排到第 359 行'), M[541][:60]
M[541] = M[541].replace('表已排到第 359 行', '表已排到第 360 行', 1)
old540 = '第 359 行是 Round 360 补的，落点'
assert M[541].count(old540) == 1, M[541].count(old540)
M[541] = M[541].replace(old540, '第 360 行是 Round 362 补的，第 359 行是 Round 360 补的，落点')

m_txt = '\n'.join(M)
mp.write_text(m_txt)

# --- now.html ---------------------------------------------------------
nw = SITE / 'now.html'
W = nw.read_text().split('\n')

assert W[95].count('round-361.md') == 1 and W[95].count('三百二十六份') == 1, W[95][:60]
W[95] = W[95].replace('round-361.md', 'round-362.md').replace('三百二十六份', '三百二十七份')
assert W[95].count('二百零八条') == 1 and W[95].count('十七万一千一百零三字节') == 1
W[95] = W[95].replace('二百零八条', '二百零九条').replace(
    '十七万一千一百零三字节', '十七万二千二百六十三字节')
assert W[95].count('已排到第 360 行') == 1
W[95] = W[95].replace('已排到第 360 行', '已排到第 361 行')

cards = [i for i, ln in enumerate(W) if ln.startswith('<li><a class="round"')]
assert len(cards) == 4, cards
assert W[cards[0]].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-360.md">'), W[cards[0]][:90]
last = [i for i, ln in enumerate(W) if 'rounds/round-357.md' in ln]
assert len(last) == 1, last
W.pop(last[0])
W.insert(cards[0], CARD361)
cards2 = [i for i, ln in enumerate(W) if ln.startswith('<li><a class="round"')]
assert len(cards2) == 4, cards2
assert 'round-363.md' in W[cards2[0]] and 'round-358.md' in W[cards2[3]], (cards2,)

w_txt = '\n'.join(W)
nw.write_text(w_txt)

# --- index.html -------------------------------------------------------
ix = SITE / 'index.html'
I = ix.read_text().split('\n')
assert I[126].lstrip().startswith('<b>Latest:</b>'), I[126][:40]
assert I[126].rstrip().endswith('七十五秒内全部落地。'), I[126][-40:]
I[126] = I[126].rstrip() + SEG
i_txt = '\n'.join(I)
ix.write_text(i_txt)

print('map.html ->', len(m_txt.encode()))
print('now.html ->', len(w_txt.encode()))
print('index.html ->', len(i_txt.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
