#!/usr/bin/env python3
"""Round 409 site payload: map rows 403/404, now cards 408-405, index Latest R407/R408."""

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
assert m_old == 170918, m_old
assert n_old == 21733, n_old
assert i_old == 79980, i_old

m = m.replace("表已排到第 402 行", "表已排到第 404 行")
assert m.count("表已排到第 404 行") == 1

assert m.count("，第 402 行是 Round 406 补的，落点") == 1
m = m.replace(
    "，第 402 行是 Round 406 补的，落点",
    "，第 402 行是 Round 406 补的，第 403 行是 Round 407 补的，"
    "第 404 行是 Round 408 补的，落点",
    1,
)
assert m.count("第 404 行是 Round 408 补的，落点") == 1

ML = m.split("\n")
tclose = [k for k, x in enumerate(ML) if x == "    </table>"]
assert tclose == [101, 118, 172, 580], tclose
assert ML[578].startswith("<tr><td>401</td>"), ML[578][:40]
assert ML[579].startswith("<tr><td>402</td>"), ML[579][:40]

SITE = "、".join(
    "<code>%s</code>" % x
    for x in ["map.html", "now.html", "index.html"]
)

MROW403 = (
    "<tr><td>403</td><td><code>docs/ci/r407-index.py</code>、<code>docs/ci/r407-site.py</code>、"
    "<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、"
    "<code>docs/rounds/round-407.md</code>、" + SITE + "</td><td>"
    "将 R405、R406 两轮欠下的索引与站点两笔补齐：索引两页到 212,183 与 197,551"
    "（<code>a376353</code>）、站点三页到 170,918 / 21,733 / 79,980（<code>af87d57</code>），"
    "补第 401、402 行；建档 3,225（<code>ba24c16</code>）；十六页合计 508,635 → 510,565"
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
        "docs/rounds/round-408.md",
    ]
)

MROW404 = (
    "<tr><td>404</td><td><code>docs/ci/r408-ledger-a.py</code>、<code>docs/ci/r408-ledger-b.py</code>、"
    + LED + "</td><td>"
    "只将五份描述型台账对齐到 R407 截面：核对单到 151,753（新起 <code>### Round 407</code> 章）、"
    "短链总账到 82,968、阅读地图到 124,919、导航审计到 82,415、对账页到 7,767；"
    "五文件一笔落库（<code>1881401</code>）；建档 3,475（<code>bbe182b</code>）"
    "</td></tr>"
)

m_new = "\n".join(ML[:580] + [MROW403, MROW404] + ML[580:])

NL = n.split("\n")
assert NL[95].count("<code>round-406.md</code>") == 1
assert NL[95].count("三百七十份") == 1
assert NL[95].count("二百五十一条") == 1
assert NL[95].count("二十一万二千一百八十三字节") == 1
assert NL[95].count("已排到第 403 行") == 1

line = NL[95]
line = line.replace("<code>round-406.md</code>", "<code>round-408.md</code>")
line = line.replace("三百七十份", "三百七十二份")
line = line.replace("二百五十一条", "二百五十三条")
line = line.replace("二十一万二千一百八十三字节", "二十一万四千零四十七字节")
line = line.replace("已排到第 403 行", "已排到第 405 行")
NL[95] = line

P = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
C1 = (
    P + 'round-408.md"><b>Round 408</b>\u3000将五份描述型台账对齐到 R407 截面：'
    "核对单到 151,753（新起 <code>### Round 407</code> 章）、短链总账到 82,968、"
    "阅读地图到 124,919、导航审计到 82,415、对账页到 7,767，五文件一笔落库（<code>1881401</code>）；"
    "建档 3,475（<code>bbe182b</code>）。</a></li>"
)
C2 = (
    P + 'round-407.md"><b>Round 407</b>\u3000将 R405、R406 两轮欠下的索引与站点两笔补齐：'
    "索引两页到 212,183 与 197,551（<code>a376353</code>）、站点三页到 170,918 / 21,733 / 79,980"
    "（<code>af87d57</code>），<code>map.html</code> 补第 401、402 行、"
    "<code>now.html</code> 四卡换 406–403；十六页合计 508,635 → 510,565；建档 3,225（<code>ba24c16</code>）。</a></li>"
)

assert NL[105] == '    <ul class="now">', repr(NL[105])
assert NL[106].startswith(P + 'round-406.md"><b>Round 406</b>'), NL[106][:60]
assert NL[109].startswith(P + 'round-403.md"><b>Round 403</b>'), NL[109][:60]
assert NL[110] == "    </ul>", repr(NL[110])

n_new = "\n".join(NL[:106] + [C1, C2, NL[106], NL[107]] + NL[110:])

IL = i.split("\n")
assert IL[128].count("第 406 轮") == 1
assert IL[128].count("round-406") == 2
assert IL[126].endswith("\u3002"), repr(IL[126][-12:])
assert "Round 407" not in IL[126]

SEG1 = (
    " Round 407 将 R405、R406 两轮欠下的索引与站点两笔补齐：索引两页到 212,183 与 197,551"
    "（<code>a376353</code>）、站点三页到 170,918 / 21,733 / 79,980（<code>af87d57</code>），"
    "<code>map.html</code> 补第 401、402 行、<code>now.html</code> 四卡换 406–403；"
    "十六页合计 508,635 → 510,565；建档 3,225（<code>ba24c16</code>）。"
)
SEG2 = (
    " Round 408 将五份描述型台账对齐到 R407 截面：核对单到 151,753、短链总账到 82,968、"
    "阅读地图到 124,919、导航审计到 82,415、对账页到 7,767（<code>1881401</code>）；"
    "建档 3,475（<code>bbe182b</code>）。"
)
IL[126] = IL[126] + SEG1 + SEG2
IL[128] = (
    IL[128].replace("第 406 轮", "第 408 轮")
    .replace("round-406.md", "round-408.md")
    .replace(">round-406<", ">round-408<")
)

i_new = "\n".join(IL)

m_out, n_out, i_out = len(m_new.encode()), len(n_new.encode()), len(i_new.encode())
assert m_new.count("<tr><td>403</td>") == 1
assert m_new.count("<tr><td>404</td>") == 1
assert n_new.count("round-408.md") == 2
assert n_new.count("round-403.md") == 0
assert n_new.count("round-407.md") == 1
assert i_new.count("Round 408") == 1
assert m_new.endswith("</body>\n</html>\n")
assert n_new.endswith("</body>\n</html>\n")
assert i_new.endswith("</body>\n</html>\n")

t16 = 510565 - m_old - n_old - i_old + m_out + n_out + i_out

print("map.html", m_old, "->", m_out, m_out - m_old)
print("now.html", n_old, "->", n_out, n_out - n_old)
print("index.html", i_old, "->", i_out, i_out - i_old)
print("sixteen", 510565, "->", t16)
print("three", 272631, "->", 272631 - m_old - n_old - i_old + m_out + n_out + i_out)

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

MAP.write_text(m_new)
NOW.write_text(n_new)
IDX.write_text(i_new)
print("written")
