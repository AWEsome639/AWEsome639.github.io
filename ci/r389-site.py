import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "map.html"
NOW = ROOT / "now.html"
IDX = ROOT / "index.html"

TR383 = (
    '<tr><td>383</td><td><code>docs/ci/r387-index.py</code>、<code>docs/ci/r387-site.py</code>、'
    '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>map.html</code>、'
    '<code>now.html</code>、<code>index.html</code>、<code>docs/rounds/round-387.md</code></td><td>'
    '将 R385、R386 两轮欠下的索引与站点两笔补齐：索引两页到 193,132 与 187,678、份数句到三百五十份；'
    '站点三页到 73,724 / 157,794 / 21,653，表后句首句数字与链尾一并推到第 382 行；'
    '两笔数据落库（<code>c2e5a37</code> / <code>c62cc14</code>）；建档 3,169（<code>ff05150</code>）</td></tr>'
)
TR384 = (
    '<tr><td>384</td><td><code>docs/ci/r388-ledger-a.py</code>、<code>docs/ci/r388-ledger-b.py</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-388.md</code></td><td>'
    '只将五份描述型台账从 R385 截面一步推到 R387：核对单到 130,405、短链总账到 76,953、'
    '阅读地图到 119,401、导航审计到 73,775、对账页到 7,037；五文件一笔落库（<code>93fd318</code>）；'
    '建档 3,764（<code>54877f4</code>）</td></tr>'
)
HEAD_OLD = "表已排到第 382 行，从 01 到现在一条不欠；"
HEAD_NEW = "表已排到第 384 行，从 01 到现在一条不欠；"
CHAIN_OLD = "第 382 行是 Round 386 补的，落点与一句话都取自各轮自己的档案"
CHAIN_NEW = "第 382 行是 Round 386 补的，第 383 行是 Round 387 补的，第 384 行是 Round 388 补的，落点与一句话都取自各轮自己的档案"

LEDGER_OLD = (
    "      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，"
    "现写到 <code>round-386.md</code>（R36 起共三百五十份），另有一份主索引和一份 153 起的补记"
    "（二百三十一条、十九万三千一百三十二字节，已排到第 383 行）；"
    "主台账从 Round 1 记到 Round 35，拆分计划已经写在索引的末尾。</span></li>"
)
LEDGER_NEW = (
    "      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，"
    "现写到 <code>round-388.md</code>（R36 起共三百五十二份），另有一份主索引和一份 153 起的补记"
    "（二百三十三条、十九万四千九百六十一字节，已排到第 385 行）；"
    "主台账从 Round 1 记到 Round 35，拆分计划已经写在索引的末尾。</span></li>"
)
BASE = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
C388 = (
    BASE + 'round-388.md"><b>Round 388</b>\u3000将五份描述型台账从 R385 截面直接推到 R387：'
    '核对单到 130,405、短链总账到 76,953、阅读地图到 119,401、导航审计到 73,775、对账页到 7,037，'
    '五文件一笔落库（<code>93fd318</code>）；建档 3,764（<code>54877f4</code>）。</a></li>'
)
C387 = (
    BASE + 'round-387.md"><b>Round 387</b>\u3000将 R385、R386 两轮欠下的索引与站点两笔补齐：'
    '索引两页到 193,132 与 187,678（<code>c2e5a37</code>）、站点三页到 73,724 / 157,794 / 21,653'
    '（<code>c62cc14</code>），<code>map.html</code> 补第 381、382 行、<code>now.html</code> 四卡换 386–383；'
    '十六页合计 489,141 → 491,105；建档 3,169（<code>ff05150</code>）。</a></li>'
)
LATEST_ADD = (
    " Round 387 将 R385、R386 两轮欠下的索引与站点两笔补齐：索引两页到 193,132 与 187,678"
    "（<code>c2e5a37</code>）、站点三页到 73,724 / 157,794 / 21,653（<code>c62cc14</code>），"
    "<code>map.html</code> 补第 381、382 行、<code>now.html</code> 四卡换 386–383；十六页合计 491,105；"
    "建档 3,169（<code>ff05150</code>）。 Round 388 将五份描述型台账从 R385 截面直接推到 R387："
    "核对单到 130,405、短链总账到 76,953、阅读地图到 119,401、导航审计到 73,775、对账页到 7,037"
    "（<code>93fd318</code>）；建档 3,764（<code>54877f4</code>）。"
)
ROUND_NEW_LINE = (
    '    分轮记录见第 388 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-388.md">round-388</a>。'
)

m_raw = MAP.read_text(); n_raw = NOW.read_text(); i_raw = IDX.read_text()
m_old, n_old, i_old = len(m_raw.encode()), len(n_raw.encode()), len(i_raw.encode())
assert m_old == 157794, m_old
assert n_old == 21653, n_old
assert i_old == 73724, i_old

# map
assert m_raw.count(HEAD_OLD) == 1
assert m_raw.count(CHAIN_OLD) == 1
M = m_raw.split("\n")
rows = [k for k, l in enumerate(M) if l.startswith("<tr><td>")]
assert len(rows) == 270, len(rows)
assert rows[-1] == 559 and M[559].startswith("<tr><td>382</td>"), rows[-1]
assert M[560].strip() == "</table>", M[560]
M[561] = M[561].replace(HEAD_OLD, HEAD_NEW).replace(CHAIN_OLD, CHAIN_NEW)
assert HEAD_NEW in M[561] and CHAIN_NEW in M[561]
M[560:560] = [TR383, TR384]
m_new = "\n".join(M)
assert m_new.count("<tr><td>") == 396, m_new.count("<tr><td>")
assert m_new.count("表已排到第") == 1
assert m_new.count("第 384 行是 Round 388 补的") == 1
assert m_new.count("<tr><td>384</td>") == 1

# now
N = n_raw.split("\n")
assert N[95] == LEDGER_OLD, N[95][:60]
assert N[106].count("Round 386") == 1 and N[109].count("Round 383") == 1
assert N[110] == "    </ul>", repr(N[110])
N[106:110] = [C388, C387, N[106], N[107]]
N[95] = LEDGER_NEW
n_new = "\n".join(N)
assert n_new.count("round-388.md") == 2, n_new.count("round-388.md")
assert n_new.count("round-387.md") == 1, n_new.count("round-387.md")
assert n_new.count("三百五十二份") == 1
assert n_new.endswith(n_raw[-60:])

# index
I = i_raw.split("\n")
assert I[126].startswith("    <b>Latest:</b>")
assert I[126].endswith("（<code>160e99c</code>）。"), I[126][-40:]
assert "第 386 轮" in I[128] and "round-386" in I[128], I[128][:40]
I[126] = I[126] + LATEST_ADD
I[128] = ROUND_NEW_LINE
i_new = "\n".join(I)
assert I[-1] == "" and I[-2] == "</html>" and I[-3] == "</body>"
assert i_new.count("Round 388 将五份描述型台账") == 1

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
