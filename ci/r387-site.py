import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "map.html"
NOW = ROOT / "now.html"
IDX = ROOT / "index.html"

TR381 = (
    '<tr><td>381</td><td><code>docs/ci/r385-index.py</code>、<code>docs/ci/r385-site.py</code>、'
    '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>map.html</code>、'
    '<code>now.html</code>、<code>index.html</code>、<code>docs/rounds/round-385.md</code></td><td>'
    '将 R383、R384 两轮欠下的索引与站点两笔补齐：索引两页到 191,301 与 186,724、份数句到三百四十六份；'
    '站点三页到 73,105 / 156,462 / 21,640，表后句首句数字与链尾一并推到第 380 行；'
    '两笔数据落库（<code>fbc92ae</code> / <code>b3617e4</code>）；建档 2,802（<code>143fcb3</code>）</td></tr>'
)
TR382 = (
    '<tr><td>382</td><td><code>docs/ci/r386-ledger-a.py</code>、<code>docs/ci/r386-ledger-b.py</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-386.md</code></td><td>'
    '只将五份描述型台账从 R383 截面一步推到 R385：核对单到 128,329、短链总账到 76,306、'
    '阅读地图到 118,776、导航审计到 72,915、对账页到 6,964；五文件一笔落库（<code>06c4e7f</code>）；'
    '建档 2,928（<code>160e99c</code>）</td></tr>'
)
HEAD_OLD = "表已排到第 380 行，从 01 到现在一条不欠；"
HEAD_NEW = "表已排到第 382 行，从 01 到现在一条不欠；"
CHAIN_OLD = "第 380 行是 Round 384 补的，落点与一句话都取自各轮自己的档案"
CHAIN_NEW = "第 380 行是 Round 384 补的，第 381 行是 Round 385 补的，第 382 行是 Round 386 补的，落点与一句话都取自各轮自己的档案"

LEDGER_OLD = (
    "      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，"
    "现写到 <code>round-384.md</code>（R36 起共三百四十八份），另有一份主索引和一份 153 起的补记"
    "（二百二十九条、十九万一千三百零一字节，已排到第 381 行）；"
    "主台账从 Round 1 记到 Round 35，拆分计划已经写在索引的末尾。</span></li>"
)
LEDGER_NEW = (
    "      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，"
    "现写到 <code>round-386.md</code>（R36 起共三百五十份），另有一份主索引和一份 153 起的补记"
    "（二百三十一条、十九万三千一百三十二字节，已排到第 383 行）；"
    "主台账从 Round 1 记到 Round 35，拆分计划已经写在索引的末尾。</span></li>"
)
BASE = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
C386 = (
    BASE + 'round-386.md"><b>Round 386</b>\u3000将五份描述型台账从 R383 截面直接推到 R385：'
    '核对单到 128,329、短链总账到 76,306、阅读地图到 118,776、导航审计到 72,915、对账页到 6,964，'
    '五文件一笔落库（<code>06c4e7f</code>）；建档 2,928（<code>160e99c</code>）。</a></li>'
)
C385 = (
    BASE + 'round-385.md"><b>Round 385</b>\u3000将 R383、R384 两轮欠下的索引与站点两笔补齐：'
    '索引两页到 191,301 与 186,724（<code>fbc92ae</code>）、站点三页到 73,105 / 156,462 / 21,640'
    '（<code>b3617e4</code>），<code>map.html</code> 补第 379、380 行、<code>now.html</code> 四卡换 384–381；'
    '十六页合计 487,190 → 489,141；建档 2,802（<code>143fcb3</code>）。</a></li>'
)
LATEST_ADD = (
    " Round 385 将 R383、R384 两轮欠下的索引与站点两笔补齐：索引两页到 191,301 与 186,724"
    "（<code>fbc92ae</code>）、站点三页到 73,105 / 156,462 / 21,640（<code>b3617e4</code>），"
    "<code>map.html</code> 补第 379、380 行、<code>now.html</code> 四卡换 384–381；十六页合计 489,141；"
    "建档 2,802（<code>143fcb3</code>）。 Round 386 将五份描述型台账从 R383 截面直接推到 R385："
    "核对单到 128,329、短链总账到 76,306、阅读地图到 118,776、导航审计到 72,915、对账页到 6,964"
    "（<code>06c4e7f</code>）；建档 2,928（<code>160e99c</code>）。"
)
ROUND_NEW_LINE = (
    '    分轮记录见第 386 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-386.md">round-386</a>。'
)

m_raw = MAP.read_text(); n_raw = NOW.read_text(); i_raw = IDX.read_text()
m_old, n_old, i_old = len(m_raw.encode()), len(n_raw.encode()), len(i_raw.encode())
assert m_old == 156462, m_old
assert n_old == 21640, n_old
assert i_old == 73105, i_old

# map
assert m_raw.count(HEAD_OLD) == 1
assert m_raw.count(CHAIN_OLD) == 1
M = m_raw.split("\n")
rows = [k for k, l in enumerate(M) if l.startswith("<tr><td>")]
assert rows[-1] == 557 and M[557].startswith("<tr><td>380</td>"), rows[-1]
assert M[558].strip() == "</table>", M[558]
M[559] = M[559].replace(HEAD_OLD, HEAD_NEW).replace(CHAIN_OLD, CHAIN_NEW)
assert HEAD_NEW in M[559] and CHAIN_NEW in M[559]
M[558:558] = [TR381, TR382]
m_new = "\n".join(M)
assert m_new.count("<tr><td>") == 394, m_new.count("<tr><td>")
assert m_new.count("表已排到第") == 1
assert m_new.count("第 382 行是 Round 386 补的") == 1

# now
N = n_raw.split("\n")
assert N[95] == LEDGER_OLD, N[95][:60]
assert N[106].count("Round 384") == 1 and N[109].count("Round 381") == 1
assert N[110] == "    </ul>", repr(N[110])
N[106:110] = [C386, C385, N[106], N[107]]
N[95] = LEDGER_NEW
n_new = "\n".join(N)
assert n_new.count("round-386.md") == 2, n_new.count("round-386.md")
assert n_new.endswith(n_raw[-60:])

# index
I = i_raw.split("\n")
assert I[126].startswith("    <b>Latest:</b>")
assert I[126].endswith("（<code>afbc8ee</code>）。"), I[126][-40:]
assert I[128] == ROUND_NEW_LINE.replace("386", "384"), I[128][:40]
I[126] = I[126] + LATEST_ADD
I[128] = ROUND_NEW_LINE
i_new = "\n".join(I)
assert I[-1] == "" and I[-2] == "</html>" and I[-3] == "</body>"

if os.environ.get("DRY") == "1":
    print("DRY map", m_old, "->", len(m_new.encode()), len(m_new.encode()) - m_old)
    print("DRY now", n_old, "->", len(n_new.encode()), len(n_new.encode()) - n_old)
    print("DRY index", i_old, "->", len(i_new.encode()), len(i_new.encode()) - i_old)
    sys.exit(0)

MAP.write_text(m_new); NOW.write_text(n_new); IDX.write_text(i_new)
print("map", m_old, "->", len(m_new.encode()), len(m_new.encode()) - m_old)
print("now", n_old, "->", len(n_new.encode()), len(n_new.encode()) - n_old)
print("index", i_old, "->", len(i_new.encode()), len(i_new.encode()) - i_old)
print("written")
