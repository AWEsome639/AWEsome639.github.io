# Round 366 site payload: map + now + index
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT

ROW362 = (
    "<tr><td>362</td><td><code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、"
    "<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、"
    "<code>docs/rounds/round-365.md</code>、<code>docs/ci/</code></td><td>"
    "将 R363 欠下的三笔台账一次推到 R364 现量：核对单到 112,202、短链总账到 69,034、"
    "阅读地图到 111,390、导航审计到 65,360、对账页到 6,161（表体插 R364 一行）；"
    "一支 runner 顺序跑两支载荷、五文件一笔落库（<code>bbaaebe</code>）；"
    "另订正 <code>round-364.md</code> 三处估数（<code>7b9cac4</code>）；建档 3,190（<code>4f6cc6a</code>）；"
    "十六页合计仍 473,966，站点三页这一轮未动</td></tr>"
)

CARD365 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-365.md">'
    "<b>Round 365</b>　将 R363 欠下的三笔台账一次推到 R364 现量：核对单到 112,202（<code>605111f</code>）、"
    "短链总账到 69,034、阅读地图到 111,390、导航审计到 65,360、对账页到 6,161，"
    "五文件一笔落库（<code>bbaaebe</code>）；另订正 <code>round-364.md</code> 三处估数为真数（<code>7b9cac4</code>）；"
    "建档 3,190（<code>4f6cc6a</code>）。</li>"
)

CARD364 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-364.md">'
    "<b>Round 364</b>　索引两页接上第 361 行、份数句到三百二十六份（<code>bf0a053</code>）；"
    "站点三页一笔到 147,429 / 21,967 / 66,636（<code>7f5378b</code>），十六页合计 473,966；"
    "建档 3,394（<code>4e83a4d</code>，R365 订正为 3,885）。</li>"
)

SEG364 = (
    " Round 364 将索引两页接上第 361 行（<code>bf0a053</code>），站点三页到 147,429 / 21,967 / 66,636"
    "（<code>7f5378b</code>），十六页合计 473,966；建档 3,394（<code>4e83a4d</code>，R365 订正为 3,885）。"
)

SEG365 = (
    " Round 365 将 R363 欠下的三笔台账一次推到 R364 现量：核对单到 112,202（<code>605111f</code>）、"
    "短链总账到 69,034、阅读地图到 111,390、导航审计到 65,360、对账页到 6,161，"
    "五文件一笔落库（<code>bbaaebe</code>）；建档 3,190（<code>4f6cc6a</code>）。"
)

# --- map.html ---------------------------------------------------------
mp = SITE / 'map.html'
M = mp.read_text().split('\n')
assert M[538].startswith('<tr><td>361</td>'), M[538][:20]
assert M[539] == '    </table>', repr(M[539])
M = M[:539] + [ROW362] + M[539:]

assert M[541].startswith('    <p style="margin-top:14px">表已排到第 361 行'), M[541][:60]
M[541] = M[541].replace('表已排到第 361 行', '表已排到第 362 行', 1)
old361 = '第 360 行是 Round 362 补的，落点'
assert M[541].count(old361) == 1, M[541].count(old361)
M[541] = M[541].replace(old361, '第 360 行是 Round 362 补的，第 362 行是 Round 366 补的，落点')

assert M[542].startswith('    <p style="margin-top:14px">表已排到第 360 行'), M[542][:60]
M[542] = M[542].replace('表已排到第 360 行', '表已排到第 361 行', 1)
old360 = '第 359 行是 Round 360 补的，落点'
assert M[542].count(old360) == 1, M[542].count(old360)
M[542] = M[542].replace(old360, '第 359 行是 Round 360 补的，第 361 行是 Round 364 补的，落点')

m_txt = '\n'.join(M)
mp.write_text(m_txt)

# --- now.html ---------------------------------------------------------
nw = SITE / 'now.html'
W = nw.read_text().split('\n')

assert W[95].count('round-362.md') == 1 and W[95].count('三百二十七份') == 1, W[95][:60]
W[95] = W[95].replace('round-362.md', 'round-365.md').replace('三百二十七份', '三百三十份')
assert W[95].count('二百零九条') == 1 and W[95].count('十七万二千二百六十三字节') == 1
W[95] = W[95].replace('二百零九条', '二百一十条').replace(
    '十七万二千二百六十三字节', '十七万三千五百二十字节')
assert W[95].count('已排到第 361 行') == 1
W[95] = W[95].replace('已排到第 361 行', '已排到第 362 行')

cards = [i for i, ln in enumerate(W) if ln.startswith('<li><a class="round"')]
assert len(cards) == 4, cards
assert 'round-363.md' in W[cards[0]], W[cards[0]][:90]
for name in ('rounds/round-358.md', 'rounds/round-359.md'):
    idx = [i for i, ln in enumerate(W) if name in ln]
    assert len(idx) == 1, (name, idx)
    W.pop(idx[0])
W.insert(cards[0], CARD364)
W.insert(cards[0], CARD365)
cards2 = [i for i, ln in enumerate(W) if ln.startswith('<li><a class="round"')]
assert len(cards2) == 4, cards2
assert 'round-365.md' in W[cards2[0]] and 'round-360.md' in W[cards2[3]], (cards2,)

w_txt = '\n'.join(W)
nw.write_text(w_txt)

# --- index.html -------------------------------------------------------
ix = SITE / 'index.html'
I = ix.read_text().split('\n')
assert I[126].lstrip().startswith('<b>Latest:</b>'), I[126][:40]
assert I[126].rstrip().endswith('只推一支 runner 顺序跑两个脚本。'), I[126][-40:]
I[126] = I[126].rstrip() + SEG364 + SEG365
i_txt = '\n'.join(I)
ix.write_text(i_txt)

print('map.html ->', len(m_txt.encode()))
print('now.html ->', len(w_txt.encode()))
print('index.html ->', len(i_txt.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
