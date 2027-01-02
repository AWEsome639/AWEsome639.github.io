#!/usr/bin/env python3
"""Round 405 site payload: map.html rows 399/400, now.html ledger sentence and four cards, index.html Latest."""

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
assert m_old == 168281, m_old
assert n_old == 21754, n_old
assert i_old == 78739, i_old

assert m.count("表已排到第 398 行") == 1
m = m.replace("表已排到第 398 行", "表已排到第 400 行", 1)
assert m.count("第 398 行是 Round 402 补的，") == 1
m = m.replace(
    "第 398 行是 Round 402 补的，",
    "第 398 行是 Round 402 补的，第 399 行是 Round 403 补的，第 400 行是 Round 404 补的，",
    1,
)

ML = m.split("\n")
hits = [k for k in range(len(ML) - 1) if ML[k].startswith("<tr><td>398</td>") and ML[k + 1] == "    </table>"]
assert len(hits) == 1, hits
k = hits[0]
assert ML[k].startswith("<tr><td>398</td><td><code>docs/ci/r402-ledger-a.py</code>"), ML[k][:80]

ROW399 = (
    "<tr><td>399</td><td><code>docs/ci/r403-index.py</code>、<code>docs/ci/r403-site.py</code>、"
    "<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、"
    "<code>docs/rounds/round-403.md</code>、<code>map.html</code>、<code>now.html</code>、"
    "<code>index.html</code></td><td>将 R401、R402 两轮欠下的索引与站点两笔补齐："
    "索引两页到 208,451 与 195,548（<code>ed3d4ad</code>）、站点三页到 168,281 / 21,754 / 78,739"
    "（<code>251d378</code>），补第 397、398 行；建档 3,443（<code>1b86b9b</code>）；"
    "十六页合计 504,769 → 506,708</td></tr>"
)

ROW400 = (
    "<tr><td>400</td><td><code>docs/ci/r404-ledger-a.py</code>、<code>docs/ci/r404-ledger-b.py</code>、"
    "<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、"
    "<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、"
    "<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-404.md</code></td>"
    "<td>只将五份描述型台账对齐到 R403 截面：核对单到 147,742（新起 "
    "<code>### Round 403</code> 章）、短链总账到 81,702、阅读地图到 123,806、导航审计到 80,763、"
    "对账页到 7,621；五文件一笔落库（<code>23c6a17</code>）；建档 3,532（<code>19f631c</code>）</td></tr>"
)

mL = ML[:k + 1] + [ROW399, ROW400] + ML[k + 1:]
m_new = "\n".join(mL)

NL = n.split("\n")
assert NL[95].startswith("      <li><b>台账</b><span>每十五分钟一轮："), NL[95][:60]
assert NL[95].count("round-402.md") == 1
NL[95] = NL[95].replace("round-402.md", "round-404.md", 1)
assert NL[95].count("三百六十六份") == 1
NL[95] = NL[95].replace("三百六十六份", "三百六十八份", 1)
assert NL[95].count("二百四十七条、二十万八千四百五十一字节，已排到第 399 行") == 1
NL[95] = NL[95].replace(
    "二百四十七条、二十万八千四百五十一字节，已排到第 399 行",
    "二百四十九条、二十一万零三百一十八字节，已排到第 401 行",
    1,
)

assert NL[106].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-402.md">')
assert NL[107].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-401.md">')
assert NL[110].strip() == "</ul>", repr(NL[110][:40])

C404 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-404.md">'
    "<b>Round 404</b>\u3000将五份描述型台账对齐到 R403 截面：核对单到 147,742"
    "（新起 <code>### Round 403</code> 章）、短链总账到 81,702、阅读地图到 123,806、"
    "导航审计到 80,763、对账页到 7,621，五文件一笔落库（<code>23c6a17</code>）；"
    "建档 3,532（<code>19f631c</code>）。</a></li>"
)

C403 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-403.md">'
    "<b>Round 403</b>\u3000将 R401、R402 两轮欠下的索引与站点两笔补齐：索引两页到 208,451 与 195,548"
    "（<code>ed3d4ad</code>）、站点三页到 168,281 / 21,754 / 78,739（<code>251d378</code>），"
    "<code>map.html</code> 补第 397、398 行、<code>now.html</code> 四卡换 402–399；"
    "十六页合计 504,769 → 506,708；建档 3,443（<code>1b86b9b</code>）。</a></li>"
)

nL = NL[:106] + [C404, C403, NL[106], NL[107]] + NL[110:]
n_new = "\n".join(nL)

IL = i.split("\n")
assert IL[126].startswith("    <b>Latest:</b> "), IL[126][:60]
assert IL[126].endswith("（<code>847d207</code>）。"), IL[126][-40:]

SEG = (
    " Round 403 将 R401、R402 两轮欠下的索引与站点两笔补齐：索引两页到 208,451 与 195,548"
    "（<code>ed3d4ad</code>）、站点三页到 168,281 / 21,754 / 78,739（<code>251d378</code>），"
    "<code>map.html</code> 补第 397、398 行、<code>now.html</code> 四卡换 402–399；"
    "十六页合计 504,769 → 506,708；建档 3,443（<code>1b86b9b</code>）。"
    " Round 404 将五份描述型台账对齐到 R403 截面：核对单到 147,742、短链总账到 81,702、"
    "阅读地图到 123,806、导航审计到 80,763、对账页到 7,621（<code>23c6a17</code>）；"
    "建档 3,532（<code>19f631c</code>）。"
)
IL[126] = IL[126] + SEG

assert IL[128].count("第 402 轮") == 1
IL[128] = IL[128].replace("第 402 轮", "第 404 轮", 1)
assert IL[128].count("round-402.md") == 1
assert IL[128].count(">round-402<") == 1
IL[128] = IL[128].replace("round-402.md", "round-404.md", 1).replace(">round-402<", ">round-404<", 1)

i_new = "\n".join(IL)

m_out, n_out, i_out = len(m_new.encode()), len(n_new.encode()), len(i_new.encode())
total_out = m_out + n_out + i_out

assert m_new.count("<tr><td>399</td>") == 1
assert m_new.count("<tr><td>400</td>") == 1
assert m_new.count("表已排到第 400 行") == 1
assert n_new.count("round-404.md") == 2
assert n_new.count("<b>Round 404</b>") == 1
assert n_new.count("<b>Round 403</b>") == 1
assert n_new.count("<b>Round 402</b>") == 1
assert n_new.count("<b>Round 401</b>") == 1
assert n_new.count("<b>Round 399</b>") == 0
assert i_new.count("Round 404 将五份") == 1
assert m_new.endswith("</body>\n</html>\n")
assert n_new.endswith("</body>\n</html>\n")
assert i_new.endswith("</body>\n</html>\n")

print("map.html", m_old, "->", m_out, m_out - m_old)
print("now.html", n_old, "->", n_out, n_out - n_old)
print("index.html", i_old, "->", i_out, i_out - i_old)
print("three", 268774, "->", total_out, total_out - 268774)
print("sixteen", 506708, "->", 506708 + (m_out - m_old) + (n_out - n_old) + (i_out - i_old))

assert m_out == 169599, m_out
assert n_out == 21743, n_out
assert i_out == 79359, i_out

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

MAP.write_text(m_new)
NOW.write_text(n_new)
IDX.write_text(i_new)
print("written")
