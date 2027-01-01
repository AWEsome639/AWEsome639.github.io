#!/usr/bin/env python3
"""Round 393 site payload: map.html rows 387/388 (and close the table after them),
now.html ledger sentence + four cards, index.html Latest tail + last line."""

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

m_old = len(m.encode())
n_old = len(n.encode())
i_old = len(i.encode())
assert m_old == 160452, m_old
assert n_old == 21668, n_old
assert i_old == 74962, i_old

# ---------- map.html ----------
M = m.split("\n")
assert M[562] == "    </table>", repr(M[562])
assert M[563].startswith("<tr><td>385</td>"), M[563][:40]
assert M[564].startswith("<tr><td>386</td>"), M[564][:40]
assert M[565].startswith('    <p style="margin-top:14px">表已排到第 386 行，'), M[565][:60]
assert M[563].count("</table>") == 0 and M[564].count("</table>") == 0

ROW387 = (
    "<tr><td>387</td><td><code>docs/ci/r391-index.py</code>、<code>docs/ci/r391-site.py</code>、"
    "<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>map.html</code>、"
    "<code>now.html</code>、<code>index.html</code>、<code>docs/rounds/round-391.md</code></td>"
    "<td>将 R389、R390 两轮欠下的索引与站点两笔补齐：索引两页到 196,896 与 189,590、"
    "份数句到三百五十二份；站点三页到 160,452 / 21,668 / 74,962，"
    "表后句首句数字与链尾一并推到第 386 行；两笔数据落库（<code>7b6b4b9</code> / <code>9120db7</code>）；"
    "建档 3,211（<code>ae68cbd</code>）</td></tr>"
)

ROW388 = (
    "<tr><td>388</td><td><code>docs/ci/r392-ledger-a.py</code>、<code>docs/ci/r392-ledger-b.py</code>、"
    "<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、"
    "<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、"
    "<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-392.md</code></td>"
    "<td>只将五份描述型台账从 R389 截面一步推到 R391：核对单到 134,867、短链总账到 78,258、"
    "阅读地图到 120,952、导航审计到 75,486、对账页到 7,183；五文件一笔落库（<code>14f7b8d</code>）；"
    "建档 2,904（<code>4258ed3</code>）</td></tr>"
)

# 收口：旧稿的 </table> 落在第 385 行之前，385 与 386 两行其实挂在表外；本轮将闭合标签移到新行之后。
M2 = M[:562] + [M[563], M[564], ROW387, ROW388, "    </table>"] + M[565:]
assert M2[567].startswith('    <p style="margin-top:14px">表已排到第 386 行，'), M2[567][:60]

tail = M2[567]
assert tail.count("表已排到第 386 行") == 1
tail = tail.replace("表已排到第 386 行", "表已排到第 388 行")
CHAIN_ANCHOR = "落点与一句话都取自各轮自己的档案，逐条记在"
assert tail.count(CHAIN_ANCHOR) == 1
tail = tail.replace(
    CHAIN_ANCHOR,
    "第 387 行是 Round 391 补的，第 388 行是 Round 392 补的，" + CHAIN_ANCHOR,
)
M2[567] = tail
m_new = "\n".join(M2)

assert m_new.count("表已排到第 388 行") == 1
assert m_new.count("第 387 行是 Round 391 补的") == 1
assert m_new.count("</table>") == 4
assert m_new.count("<table") == 4
assert m_new.count("<tr><td>387</td>") == 1
assert m_new.count("<tr><td>388</td>") == 1

# ---------- now.html ----------
N = n.split("\n")
LED = N[95]
assert LED.startswith("      <li><b>台账</b>"), LED[:40]
for old, new in [
    ("<code>round-390.md</code>", "<code>round-392.md</code>"),
    ("R36 起共三百五十四份", "R36 起共三百五十六份"),
    ("二百三十五条", "二百三十七条"),
    ("十九万六千八百九十六字节", "十九万八千七百九十二字节"),
    ("已排到第 387 行", "已排到第 389 行"),
]:
    assert LED.count(old) == 1, old
    LED = LED.replace(old, new)
N[95] = LED

assert N[110].strip() == "</ul>", repr(N[110])
old_cards = N[106:110]
assert old_cards[0].count("round-390.md") == 1
assert old_cards[3].count("round-387.md") == 1

P = "https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/"

C392 = (
    '<li><a class="round" href="' + P + 'round-392.md"><b>Round 392</b>　'
    "将五份描述型台账从 R389 截面直接推到 R391：核对单到 134,867、短链总账到 78,258、"
    "阅读地图到 120,952、导航审计到 75,486、对账页到 7,183，五文件一笔落库"
    "（<code>14f7b8d</code>）；建档 2,904（<code>4258ed3</code>）。</a></li>"
)

C391 = (
    '<li><a class="round" href="' + P + 'round-391.md"><b>Round 391</b>　'
    "将 R389、R390 两轮欠下的索引与站点两笔补齐：索引两页到 196,896 与 189,590"
    "（<code>7b6b4b9</code>）、站点三页到 160,452 / 21,668 / 74,962（<code>9120db7</code>），"
    "<code>map.html</code> 补第 385、386 行、<code>now.html</code> 四卡换 390–387；"
    "十六页合计 493,068 → 495,016；建档 3,211（<code>ae68cbd</code>）。</a></li>"
)

N2 = N[:106] + [C392, C391, old_cards[0], old_cards[1]] + N[110:]
n_new = "\n".join(N2)
assert n_new.count('<a class="round"') == 4
assert n_new.count("round-392.md") == 2  # 台账句 + 新卡
assert n_new.count("round-391.md") == 1
assert n_new.count("round-388.md") == 0

# ---------- index.html ----------
I = i.split("\n")
LAT = I[126]
assert LAT.startswith("    <b>Latest:</b> "), LAT[:30]
assert LAT.endswith("建档 3,168（<code>2883cfd</code>）。"), LAT[-60:]

SEG391 = (
    " Round 391 将 R389、R390 两轮欠下的索引与站点两笔补齐：索引两页到 196,896 与 189,590"
    "（<code>7b6b4b9</code>）、站点三页到 160,452 / 21,668 / 74,962（<code>9120db7</code>），"
    "<code>map.html</code> 补第 385、386 行、<code>now.html</code> 四卡换 390–387；"
    "十六页合计 495,016；建档 3,211（<code>ae68cbd</code>）。"
)
SEG392 = (
    " Round 392 将五份描述型台账从 R389 截面直接推到 R391：核对单到 134,867、短链总账到 78,258、"
    "阅读地图到 120,952、导航审计到 75,486、对账页到 7,183（<code>14f7b8d</code>）；"
    "建档 2,904（<code>4258ed3</code>）。"
)
I[126] = LAT + SEG391 + SEG392

assert I[128].startswith("    分轮记录见第 390 轮 "), I[128][:40]
OLD_LAST = (
    "    分轮记录见第 390 轮 <a href=\"https://github.com/AWEsome639/AWEsome639/blob/main/"
    "docs/rounds/round-390.md\">round-390</a>。"
)
assert I[128] == OLD_LAST, repr(I[128])
I[128] = (
    "    分轮记录见第 392 轮 <a href=\"https://github.com/AWEsome639/AWEsome639/blob/main/"
    "docs/rounds/round-392.md\">round-392</a>。"
)
i_new = "\n".join(I)

assert i_new.count("round-392") == 2
assert i_new.count("round-390") == 0  # 末行改指之后旧名整页归零
assert i_new.count("Round 390") == 1  # Latest 里那一段仍是 R390 的记述
assert i_new.count("Round 392 将五份") == 1

m_out = len(m_new.encode())
n_out = len(n_new.encode())
i_out = len(i_new.encode())
print("map.html", m_old, "->", m_out, m_out - m_old)
print("now.html", n_old, "->", n_out, n_out - n_old)
print("index.html", i_old, "->", i_out, i_out - i_old)
print("sixteen-page total", 495016 - m_old - n_old - i_old + m_out + n_out + i_out)

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

MAP.write_text(m_new)
NOW.write_text(n_new)
IDX.write_text(i_new)
print("written")
