#!/usr/bin/env python3
"""Round 407 site payload: map rows 401/402, now cards 406-403, index Latest R405/R406."""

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
assert m_old == 169599, m_old
assert n_old == 21743, n_old
assert i_old == 79359, i_old

# ---- map.html: sentences first, then rows ----
assert m.count("表已排到第 400 行") == 1
m = m.replace("表已排到第 400 行", "表已排到第 402 行")
assert m.count("表已排到第 402 行") == 1

m = m.replace(
    "，第 400 行是 Round 404 补的，落点",
    "，第 400 行是 Round 404 补的，第 401 行是 Round 405 补的，"
    "第 402 行是 Round 406 补的，落点",
    1,
)
assert m.count("第 402 行是 Round 406 补的，落点") == 1

ML = m.split("\n")
tclose = [k for k, x in enumerate(ML) if x == "    </table>"]
assert tclose == [101, 118, 172, 578], tclose
assert ML[576].startswith("<tr><td>399</td>"), ML[576][:40]
assert ML[577].startswith("<tr><td>400</td>"), ML[577][:40]

SITE = "、".join(
    "<code>%s</code>" % x
    for x in ["map.html", "now.html", "index.html"]
)

MROW401 = (
    "<tr><td>401</td><td><code>docs/ci/r405-index.py</code>、<code>docs/ci/r405-site.py</code>、"
    "<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、"
    "<code>docs/rounds/round-405.md</code>、" + SITE + "</td><td>"
    "将 R403、R404 两轮欠下的索引与站点两笔补齐：索引两页到 210,318 与 196,549"
    "（<code>309fcc5</code>）、站点三页到 169,599 / 21,743 / 79,359（<code>2e7f673</code>），"
    "补第 399、400 行；建档 3,142（<code>6ae6511</code>）；十六页合计 506,708 → 508,635"
    "</td></tr>"
)

LED = "、".join(
    "<code>%s</code>" % x
    for x in [
        "docs/publish-checks.md",
        "docs/shortlink-inventory.md",
        "docs/reading-map.md",
        "docs/site-nav-audit.md",
        "docs/rounds/sums-audit.md",
        "docs/rounds/round-406.md",
    ]
)

MROW402 = (
    "<tr><td>402</td><td><code>docs/ci/r406-ledger-a.py</code>、<code>docs/ci/r406-ledger-b.py</code>、"
    + LED + "</td><td>"
    "只将五份描述型台账对齐到 R405 截面：核对单到 149,734（新起 <code>### Round 405</code> 章）、"
    "短链总账到 82,335、阅读地图到 124,364、导航审计到 81,589、对账页到 7,694；"
    "五文件一笔落库（<code>c2f4765</code>）；建档 3,410（<code>039ab5af</code>）"
    "</td></tr>"
)

m_new = "\n".join(ML[:578] + [MROW401, MROW402] + ML[578:])

# ---- now.html: ledger sentence, then cards ----
NL = n.split("\n")
assert NL[95].count("<code>round-404.md</code>") == 1
assert NL[95].count("三百六十八份") == 1
assert NL[95].count("二百四十九条") == 1
assert NL[95].count("二十一万零三百一十八字节") == 1
assert NL[95].count("已排到第 401 行") == 1

line = NL[95]
line = line.replace("<code>round-404.md</code>", "<code>round-406.md</code>")
line = line.replace("三百六十八份", "三百七十份")
line = line.replace("二百四十九条", "二百五十一条")
line = line.replace("二十一万零三百一十八字节", "二十一万二千一百八十三字节")
line = line.replace("已排到第 401 行", "已排到第 403 行")
NL[95] = line

P = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
C1 = (
    P + 'round-406.md"><b>Round 406</b>\u3000将五份描述型台账对齐到 R405 截面：'
    "核对单到 149,734（新起 <code>### Round 405</code> 章）、短链总账到 82,335、"
    "阅读地图到 124,364、导航审计到 81,589、对账页到 7,694，五文件一笔落库（<code>c2f4765</code>）；"
    "建档 3,410（<code>039ab5af</code>）。</a></li>"
)
C2 = (
    P + 'round-405.md"><b>Round 405</b>\u3000将 R403、R404 两轮欠下的索引与站点两笔补齐：'
    "索引两页到 210,318 与 196,549（<code>309fcc5</code>）、站点三页到 169,599 / 21,743 / 79,359"
    "（<code>2e7f673</code>），<code>map.html</code> 补第 399、400 行、"
    "<code>now.html</code> 四卡换 404–401；十六页合计 506,708 → 508,635；建档 3,142（<code>6ae6511</code>）。</a></li>"
)

assert NL[105] == '    <ul class="now">', repr(NL[105])
assert NL[106].startswith(P + 'round-404.md"><b>Round 404</b>'), NL[106][:60]
assert NL[109].startswith(P + 'round-401.md"><b>Round 401</b>'), NL[109][:60]
assert NL[110] == "    </ul>", repr(NL[110])

n_new = "\n".join(NL[:106] + [C1, C2, NL[106], NL[107]] + NL[110:])

# ---- index.html: Latest segments, then the tail line ----
IL = i.split("\n")
assert IL[128].count("第 404 轮") == 1
assert IL[128].count("round-404") == 2
assert IL[126].endswith("\u3002"), repr(IL[126][-12:])
assert "Round 405" not in IL[126]

SEG1 = (
    " Round 405 将 R403、R404 两轮欠下的索引与站点两笔补齐：索引两页到 210,318 与 196,549"
    "（<code>309fcc5</code>）、站点三页到 169,599 / 21,743 / 79,359（<code>2e7f673</code>），"
    "<code>map.html</code> 补第 399、400 行、<code>now.html</code> 四卡换 404–401；"
    "十六页合计 506,708 → 508,635；建档 3,142（<code>6ae6511</code>）。"
)
SEG2 = (
    " Round 406 将五份描述型台账对齐到 R405 截面：核对单到 149,734、短链总账到 82,335、"
    "阅读地图到 124,364、导航审计到 81,589、对账页到 7,694（<code>c2f4765</code>）；"
    "建档 3,410（<code>039ab5af</code>）。"
)
IL[126] = IL[126] + SEG1 + SEG2
IL[128] = (
    IL[128].replace("第 404 轮", "第 406 轮")
    .replace("round-404.md", "round-406.md")
    .replace(">round-404<", ">round-406<")
)

i_new = "\n".join(IL)

m_out, n_out, i_out = len(m_new.encode()), len(n_new.encode()), len(i_new.encode())
assert m_new.count("<tr><td>401</td>") == 1
assert m_new.count("<tr><td>402</td>") == 1
assert n_new.count("round-406.md") == 2
assert n_new.count("round-401.md") == 0
assert i_new.count("Round 406") == 1
assert m_new.endswith("</body>\n</html>\n")
assert n_new.endswith("</body>\n</html>\n")
assert i_new.endswith("</body>\n</html>\n")

t16 = 508635 - m_old - n_old - i_old + m_out + n_out + i_out

print("map.html", m_old, "->", m_out, m_out - m_old)
print("now.html", n_old, "->", n_out, n_out - n_old)
print("index.html", i_old, "->", i_out, i_out - i_old)
print("sixteen", 508635, "->", t16)
print("three", 270701, "->", 270701 - 169599 - 21743 - 79359 + m_out + n_out + i_out)

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

MAP.write_text(m_new)
NOW.write_text(n_new)
IDX.write_text(i_new)
print("written")
