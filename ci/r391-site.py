#!/usr/bin/env python3
"""Round 391 site payload：将 R389、R390 两轮接进站点三页。

- map.html：表体插第 385、386 行（行号 = 轮次 − 4），表后句首句从第 384 行改到第 386 行、链尾续两句
- now.html：台账句到 round-390.md / 三百五十四份 / 二百三十五条 / 196,896 字节 / 第 387 行；四卡换 390–387
- index.html：Latest 末尾续 R389、R390 两段；尾句改指 round-390

写法照 ci/r389-site.py：先断言现量，再改动，带 DRY=1 闸。
"""

import os
import re
from pathlib import Path

DRY = os.environ.get("DRY") == "1"

ROOT = Path(__file__).resolve().parent.parent

M_PATH = ROOT / "map.html"
N_PATH = ROOT / "now.html"
I_PATH = ROOT / "index.html"

M = M_PATH.read_text(encoding="utf-8")
N = N_PATH.read_text(encoding="utf-8")
I = I_PATH.read_text(encoding="utf-8")

m_old, n_old, i_old = len(M.encode()), len(N.encode()), len(I.encode())
assert m_old == 159123, m_old
assert n_old == 21668, n_old
assert i_old == 74343, i_old

M_LINES = M.split("\n")
N_LINES = N.split("\n")
I_LINES = I.split("\n")

# ---------------- map.html ----------------
HEAD_OLD = "表已排到第 384 行"
CHAIN_OLD = "第 383 行是 Round 387 补的，第 384 行是 Round 388 补的，"
CHAIN_NEW = (
    "第 383 行是 Round 387 补的，第 384 行是 Round 388 补的，"
    "第 385 行是 Round 389 补的，第 386 行是 Round 390 补的，"
)

hits = [k for k, l in enumerate(M_LINES) if l.startswith("    <p style=\"margin-top:14px\">表已排到第")]
assert len(hits) == 1, hits
t = hits[0]
print("head line", t, len(M_LINES[t].encode()))
assert M_LINES[t].count(HEAD_OLD) == 1
assert M_LINES[t].count(CHAIN_OLD) == 1

M_LINES[t] = M_LINES[t].replace(HEAD_OLD, "表已排到第 386 行")
M_LINES[t] = M_LINES[t].replace(CHAIN_OLD, CHAIN_NEW)
print("head after", len(M_LINES[t].encode()), M_LINES[t].count("表已排到第 386 行"))

assert M_LINES[t - 1].strip() == "</table>", M_LINES[t - 1]
assert M_LINES[t - 2].startswith("<tr><td>384</td>"), M_LINES[t - 2][:40]

ROW385 = (
    "<tr><td>385</td><td><code>docs/ci/r389-index.py</code>、<code>docs/ci/r389-site.py</code>、<code>docs/rounds/index-tail.md</code>、"
    "<code>docs/rounds/README.md</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code>、<code>docs/rounds/round-389.md</code></td>"
    "<td>将 R387、R388 两轮欠下的索引与站点两笔补齐：索引两页到 194,961 与 188,626、份数句到三百五十份；"
    "站点三页到 159,123 / 21,668 / 74,343，表后句首句数字与链尾一并推到第 384 行；"
    "两笔数据落库（<code>ad5ea8f</code> / <code>0a728d0</code>）；建档 2,919（<code>f483768</code>）</td></tr>"
)

ROW386 = (
    "<tr><td>386</td><td><code>docs/ci/r390-ledger-a.py</code>、<code>docs/ci/r390-ledger-b.py</code>、<code>docs/publish-checks.md</code>、"
    "<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、"
    "<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-390.md</code></td>"
    "<td>只将五份描述型台账从 R387 截面一步推到 R389：核对单到 132,685、短链总账到 77,603、阅读地图到 120,150、"
    "导航审计到 74,608、对账页到 7,110；五文件一笔落库（<code>72f5c6f</code>）；建档 3,168（<code>2883cfd</code>）</td></tr>"
)

M_LINES[t:t] = [ROW385, ROW386]

M_OUT = "\n".join(M_LINES)

# ---------------- now.html ----------------
LEDGER_OLD = "现写到 <code>round-388.md</code>（R36 起共三百五十二份）"
LEDGER_NEW = "现写到 <code>round-390.md</code>（R36 起共三百五十四份）"
TAIL_OLD = "（二百三十三条、十九万四千九百六十一字节，已排到第 385 行）"
TAIL_NEW = "（二百三十五条、十九万六千八百九十六字节，已排到第 387 行）"

n_hits = [k for k, l in enumerate(N_LINES) if LEDGER_OLD in l]
assert len(n_hits) == 1, n_hits
g = n_hits[0]
print("ledger line", g, len(N_LINES[g].encode()))
assert N_LINES[g].count(TAIL_OLD) == 1
assert N.count("round-388.md") == 2, N.count("round-388.md")

N_LINES[g] = N_LINES[g].replace(LEDGER_OLD, LEDGER_NEW).replace(TAIL_OLD, TAIL_NEW)
print("ledger after", len(N_LINES[g].encode()))

cards = [k for k, l in enumerate(N_LINES) if '<li><a class="round"' in l]
print("cards", cards, [re.search(r"Round (\d+)", N_LINES[k]).group(1) for k in cards])
assert len(cards) == 4
assert [re.search(r"Round (\d+)", N_LINES[k]).group(1) for k in cards] == ["388", "387", "386", "385"]
assert N_LINES[cards[3] + 1].strip() == "</ul>"

LINK = "https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/"

C390 = (
    '<li><a class="round" href="' + LINK + 'round-390.md"><b>Round 390</b>　将五份描述型台账从 R387 截面直接推到 R389：'
    "核对单到 132,685、短链总账到 77,603、阅读地图到 120,150、导航审计到 74,608、对账页到 7,110，"
    "五文件一笔落库（<code>72f5c6f</code>）；建档 3,168（<code>2883cfd</code>）。</a></li>"
)

C389 = (
    '<li><a class="round" href="' + LINK + 'round-389.md"><b>Round 389</b>　将 R387、R388 两轮欠下的索引与站点两笔补齐：'
    "索引两页到 194,961 与 188,626（<code>ad5ea8f</code>）、站点三页到 159,123 / 21,668 / 74,343（<code>0a728d0</code>），"
    "<code>map.html</code> 补第 383、384 行、<code>now.html</code> 四卡换 388–385；十六页合计 491,105 → 493,068；"
    "建档 2,919（<code>f483768</code>）。</a></li>"
)

drop = {cards[2], cards[3]}
N2 = [l for k, l in enumerate(N_LINES) if k not in drop]
first = next(k for k, l in enumerate(N2) if '<li><a class="round"' in l)
N2[first:first] = [C390, C389]

N_OUT = "\n".join(N2)

# ---------------- index.html ----------------
LAT_OLD = "（<code>54877f4</code>）。"
l_hits = [k for k, l in enumerate(I_LINES) if l.startswith("    <b>Latest:</b> ")]
assert len(l_hits) == 1
li = l_hits[0]
print("latest line", li, len(I_LINES[li].encode()))
assert I_LINES[li].endswith(LAT_OLD), repr(I_LINES[li][-60:])

ADD = (
    " Round 389 将 R387、R388 两轮欠下的索引与站点两笔补齐：索引两页到 194,961 与 188,626（<code>ad5ea8f</code>）、"
    "站点三页到 159,123 / 21,668 / 74,343（<code>0a728d0</code>），<code>map.html</code> 补第 383、384 行、"
    "<code>now.html</code> 四卡换 388–385；十六页合计 493,068；建档 2,919（<code>f483768</code>）。"
    " Round 390 将五份描述型台账从 R387 截面直接推到 R389：核对单到 132,685、短链总账到 77,603、阅读地图到 120,150、"
    "导航审计到 74,608、对账页到 7,110（<code>72f5c6f</code>）；建档 3,168（<code>2883cfd</code>）。"
)
I_LINES[li] = I_LINES[li] + ADD
print("latest after", len(I_LINES[li].encode()))

TAILROW_OLD = "分轮记录见第 388 轮"
t_hits = [k for k, l in enumerate(I_LINES) if TAILROW_OLD in l]
assert len(t_hits) == 1, t_hits
ti = t_hits[0]
print("tail row", ti, len(I_LINES[ti].encode()), I_LINES[ti])
I_LINES[ti] = I_LINES[ti].replace("第 388 轮", "第 390 轮").replace("round-388.md", "round-390.md").replace(">round-388<", ">round-390<")
assert I_LINES[ti].count("round-390.md") == 1
assert len(I_LINES[ti].encode()) == 133, len(I_LINES[ti].encode())

I_OUT = "\n".join(I_LINES)

m_new, n_new, i_new = len(M_OUT.encode()), len(N_OUT.encode()), len(I_OUT.encode())
print("map", m_old, "->", m_new, m_new - m_old)
print("now", n_old, "->", n_new, n_new - n_old)
print("index", i_old, "->", i_new, i_new - i_old)
print("total", m_old + n_old + i_old, "->", m_new + n_new + i_new)
print("rows", len(ROW385.encode()), len(ROW386.encode()), "cards", len(C390.encode()), len(C389.encode()))

assert M_OUT.count("<tr><td>") == M.count("<tr><td>") + 2
assert M_OUT.count("表已排到第 386 行") == 1
assert M_OUT.count("</table>") == 4
assert N_OUT.count("round-390.md") == 2, N_OUT.count("round-390.md")
assert N_OUT.count("round-386.md") == 0
assert N_OUT.count("round-387.md") == 1
assert I_OUT.endswith("</html>\n")

if DRY:
    print("dry run, nothing written")
else:
    M_PATH.write_text(M_OUT, encoding="utf-8")
    N_PATH.write_text(N_OUT, encoding="utf-8")
    I_PATH.write_text(I_OUT, encoding="utf-8")
    print("written")
