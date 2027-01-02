#!/usr/bin/env python3
"""Round 403 site payload: map.html rows 397/398, now.html ledger sentence and four cards, index.html Latest."""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "map.html"
NOW = ROOT / "now.html"
IDX = ROOT / "index.html"
DRY = os.environ.get("DRY") == "1"

m = MAP.read_text()
n = NOW.read_text()
i = IDX.read_text()

m_old, n_old, i_old = len(m.encode()), len(n.encode()), len(i.encode())
assert m_old == 166952, m_old
assert n_old == 21775, n_old
assert i_old == 78108, i_old

# ---------- map.html ----------
assert m.count("表已排到第 396 行") == 1
m = m.replace("表已排到第 396 行", "表已排到第 398 行", 1)
assert m.count("第 396 行是 Round 400 补的，") == 1
m = m.replace(
    "第 396 行是 Round 400 补的，",
    "第 396 行是 Round 400 补的，第 397 行是 Round 401 补的，第 398 行是 Round 402 补的，",
    1,
)

ML = m.split("\n")
hits = [k for k in range(len(ML) - 1) if ML[k].startswith("<tr><td>396</td>") and ML[k + 1] == "    </table>"]
assert len(hits) == 1, hits
k = hits[0]
assert ML[k].startswith("<tr><td>396</td><td><code>docs/ci/r400-ledger-a.py</code>"), ML[k][:80]

ROW397 = (
    "<tr><td>397</td><td><code>docs/ci/r401-index.py</code>、<code>docs/ci/r401-site.py</code>、"
    "<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、"
    "<code>docs/rounds/round-401.md</code>、<code>map.html</code>、<code>now.html</code>、"
    "<code>index.html</code></td><td>将 R399、R400 两轮欠下的索引与站点两笔补齐："
    "索引两页到 206,573 与 194,536（<code>731ca48</code>）、站点三页到 166,952 / 21,775 / 78,108"
    "（<code>3c4f348</code>），补第 395、396 行；建档 3,428（<code>b5a5f81</code>）；"
    "十六页合计 502,804 → 504,769</td></tr>"
)

ROW398 = (
    "<tr><td>398</td><td><code>docs/ci/r402-ledger-a.py</code>、<code>docs/ci/r402-ledger-b.py</code>、"
    "<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、"
    "<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、"
    "<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-402.md</code></td>"
    "<td>只将五份描述型台账从 R399 截面一步推到 R401：核对单到 145,743（新起 "
    "<code>### Round 401</code> 章）、短链总账到 81,062、阅读地图到 123,274、导航审计到 79,937、"
    "对账页到 7,548；五文件一笔落库（<code>7484ded</code>）；建档 3,476（<code>847d207</code>）</td></tr>"
)

mL = ML[:k + 1] + [ROW397, ROW398] + ML[k + 1:]
m_new = "\n".join(mL)

# ---------- now.html ----------
NL = n.split("\n")
assert NL[95].startswith("      <li><b>台账</b><span>每十五分钟一轮："), NL[95][:60]
assert NL[95].count("round-400.md") == 1
NL[95] = NL[95].replace("round-400.md", "round-402.md", 1)
assert NL[95].count("三百六十四份") == 1
NL[95] = NL[95].replace("三百六十四份", "三百六十六份", 1)
assert NL[95].count("二百四十五条、二十万六千五百七十三字节，已排到第 397 行") == 1
NL[95] = NL[95].replace(
    "二百四十五条、二十万六千五百七十三字节，已排到第 397 行",
    "二百四十七条、二十万八千四百五十一字节，已排到第 399 行",
    1,
)

assert NL[106].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-400.md">')
assert NL[107].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-399.md">')
assert NL[110].strip() == "</ul>", repr(NL[110][:40])

C402 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-402.md">'
    "<b>Round 402</b>\u3000将五份描述型台账从 R399 截面直接推到 R401：核对单到 145,743"
    "（新起 <code>### Round 401</code> 章）、短链总账到 81,062、阅读地图到 123,274、"
    "导航审计到 79,937、对账页到 7,548，五文件一笔落库（<code>7484ded</code>）；"
    "建档 3,476（<code>847d207</code>）。</a></li>"
)

C401 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-401.md">'
    "<b>Round 401</b>\u3000将 R399、R400 两轮欠下的索引与站点两笔补齐：索引两页到 206,573 与 194,536"
    "（<code>731ca48</code>）、站点三页到 166,952 / 21,775 / 78,108（<code>3c4f348</code>），"
    "<code>map.html</code> 补第 395、396 行、<code>now.html</code> 四卡换 400–397；"
    "十六页合计 502,804 → 504,769；建档 3,428（<code>b5a5f81</code>）。</a></li>"
)

nL = NL[:106] + [C402, C401, NL[106], NL[107]] + NL[110:]
n_new = "\n".join(nL)

# ---------- index.html ----------
IL = i.split("\n")
assert IL[126].startswith("    <b>Latest:</b> "), IL[126][:60]
assert IL[126].endswith("（<code>6cda9c9</code>）。"), IL[126][-40:]

SEG = (
    " Round 401 将 R399、R400 两轮欠下的索引与站点两笔补齐：索引两页到 206,573 与 194,536"
    "（<code>731ca48</code>）、站点三页到 166,952 / 21,775 / 78,108（<code>3c4f348</code>），"
    "<code>map.html</code> 补第 395、396 行、<code>now.html</code> 四卡换 400–397；"
    "十六页合计 502,804 → 504,769；建档 3,428（<code>b5a5f81</code>）。"
    " Round 402 将五份描述型台账从 R399 截面直接推到 R401：核对单到 145,743、短链总账到 81,062、"
    "阅读地图到 123,274、导航审计到 79,937、对账页到 7,548（<code>7484ded</code>）；"
    "建档 3,476（<code>847d207</code>）。"
)
IL[126] = IL[126] + SEG

assert IL[128].count("第 400 轮") == 1
IL[128] = IL[128].replace("第 400 轮", "第 402 轮", 1)
assert IL[128].count("round-400.md") == 1
assert IL[128].count(">round-400<") == 1
IL[128] = IL[128].replace("round-400.md", "round-402.md", 1).replace(">round-400<", ">round-402<", 1)

i_new = "\n".join(IL)

m_out, n_out, i_out = len(m_new.encode()), len(n_new.encode()), len(i_new.encode())
total_out = m_out + n_out + i_out

assert m_new.count("<tr><td>397</td>") == 1
assert m_new.count("<tr><td>398</td>") == 1
assert m_new.count("表已排到第 398 行") == 1
assert n_new.count("round-402.md") == 2  # 台账句一枚 + 新卡 href 一枚
assert n_new.count("<b>Round 402</b>") == 1
assert n_new.count("<b>Round 401</b>") == 1
assert n_new.count("<b>Round 400</b>") == 1
assert n_new.count("<b>Round 399</b>") == 1
assert n_new.count("<b>Round 397</b>") == 0
assert i_new.count("Round 402 将五份") == 1
assert m_new.endswith("</body>\n</html>\n")
assert n_new.endswith("</body>\n</html>\n")
assert i_new.endswith("</body>\n</html>\n")

print("map.html", m_old, "->", m_out, m_out - m_old)
print("now.html", n_old, "->", n_out, n_out - n_old)
print("index.html", i_old, "->", i_out, i_out - i_old)
print("three", 266835, "->", total_out, total_out - 266835)
print("sixteen", 504769, "->", 504769 + (m_out - m_old) + (n_out - n_old) + (i_out - i_old))

assert m_out == 168281, m_out
assert n_out == 21754, n_out
assert i_out == 78739, i_out

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

MAP.write_text(m_new)
NOW.write_text(n_new)
IDX.write_text(i_new)
print("written")
