#!/usr/bin/env python3
"""Round 397 site payload: map rows 391/392, now ledger句与四卡, index Latest 两段。"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "map.html"
NOW = ROOT / "now.html"
IDX = ROOT / "index.html"
DRY = os.environ.get("DRY") == "1"

GH = "https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/"
m = MAP.read_text()
n = NOW.read_text()
i = IDX.read_text()

m_old, n_old, i_old = len(m.encode()), len(n.encode()), len(i.encode())
assert m_old == 163047, m_old
assert n_old == 21665, n_old
assert i_old == 76194, i_old

# ---------- map.html ----------
HEAD_OLD = "表已排到第 390 行"
HEAD_NEW = "表已排到第 392 行"
assert m.count(HEAD_OLD) == 1
m2 = m.replace(HEAD_OLD, HEAD_NEW)

CHAIN_OLD = "第 389 行是 Round 393 补的，第 390 行是 Round 394 补的，"
CHAIN_NEW = CHAIN_OLD + "第 391 行是 Round 395 补的，第 392 行是 Round 396 补的，"
assert m2.count(CHAIN_OLD) == 1
m2 = m2.replace(CHAIN_OLD, CHAIN_NEW)

ROW391 = (
    "<tr><td>391</td><td><code>docs/ci/r395-index.py</code>、<code>docs/ci/r395-site.py</code>、"
    "<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、"
    "<code>docs/rounds/round-395.md</code></td><td>只将 R393、R394 两轮欠下的索引与站点两笔补齐："
    "索引两页到 200,682 与 191,518（<code>ed0cde0</code>）、站点三页到 163,047 / 21,665 / 76,194"
    "（<code>6c37a38</code>），<code>map.html</code> 补第 389、390 行、<code>now.html</code> 四卡换 394–391；"
    "十六页合计 498,840；建档 3,118（<code>60cbe04</code>）</td></tr>"
)
ROW392 = (
    "<tr><td>392</td><td><code>docs/ci/r396-ledger-a.py</code>、<code>docs/ci/r396-ledger-b.py</code>、"
    "<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、"
    "<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、"
    "<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-396.md</code></td><td>"
    "只将五份描述型台账从 R393 截面一步推到 R395：核对单到 139,352、短链总账到 79,665、"
    "阅读地图到 121,786、导航审计到 77,399、对账页到 7,329；五文件一笔落库（<code>6f1dcac</code>）；"
    "建档 3,269（<code>581045b</code>）</td></tr>"
)

ML = m2.split("\n")
tclose = [k for k in range(len(ML)) if ML[k] == "    </table>" and ML[k - 1].startswith("<tr><td>390</td>")]
assert len(tclose) == 1, tclose
tc = tclose[0]
m_final = "\n".join(ML[:tc] + [ROW391, ROW392] + ML[tc:])

# ---------- now.html ----------
S_OLD = (
    "      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，现写到 "
    "<code>round-394.md</code>（R36 起共三百五十八份），另有一份主索引和一份 153 起的补记"
    "（二百三十九条、二十万零六百八十二字节，已排到第 391 行）；主台账从 Round 1 记到 Round 35，"
    "拆分计划已经写在索引的末尾。</span></li>"
)
S_NEW = (
    "      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，现写到 "
    "<code>round-396.md</code>（R36 起共三百六十份），另有一份主索引和一份 153 起的补记"
    "（二百四十一条、二十万二千六百四十字节，已排到第 393 行）；主台账从 Round 1 记到 Round 35，"
    "拆分计划已经写在索引的末尾。</span></li>"
)
assert n.count(S_OLD) == 1
n2 = n.replace(S_OLD, S_NEW)

C396 = (
    '<li><a class="round" href="' + GH + 'round-396.md"><b>Round 396</b>\u3000'
    "将五份描述型台账从 R393 截面直接推到 R395：核对单到 139,352、短链总账到 79,665、"
    "阅读地图到 121,786、导航审计到 77,399、对账页到 7,329，五文件一笔落库（<code>6f1dcac</code>）；"
    "建档 3,269（<code>581045b</code>）。</a></li>"
)
C395 = (
    '<li><a class="round" href="' + GH + 'round-395.md"><b>Round 395</b>\u3000'
    "将 R393、R394 两轮欠下的索引与站点两笔补齐：索引两页到 200,682 与 191,518（<code>ed0cde0</code>）、"
    "站点三页到 163,047 / 21,665 / 76,194（<code>6c37a38</code>），<code>map.html</code> 补第 389、390 行、"
    "<code>now.html</code> 四卡换 394–391；十六页合计 496,967 → 498,840；建档 3,118（<code>60cbe04</code>）。"
    "</a></li>"
)

NL = n2.split("\n")
assert NL[106].startswith('<li><a class="round" href="' + GH + 'round-394.md"'), NL[106][:60]
assert NL[107].startswith('<li><a class="round" href="' + GH + 'round-393.md"'), NL[107][:60]
assert NL[108].startswith('<li><a class="round" href="' + GH + 'round-392.md"'), NL[108][:60]
assert NL[109].startswith('<li><a class="round" href="' + GH + 'round-391.md"'), NL[109][:60]
assert NL[110] == "    </ul>", repr(NL[110])
n_final = "\n".join(NL[:106] + [C396, C395, NL[106], NL[107]] + NL[110:])

# ---------- index.html ----------
SEG = (
    " Round 395 将 R393、R394 两轮欠下的索引与站点两笔补齐：索引两页到 200,682 与 191,518"
    "（<code>ed0cde0</code>）、站点三页到 163,047 / 21,665 / 76,194（<code>6c37a38</code>），"
    "<code>map.html</code> 补第 389、390 行、<code>now.html</code> 四卡换 394–391；"
    "十六页合计 496,967 → 498,840；建档 3,118（<code>60cbe04</code>）。"
    " Round 396 将五份描述型台账从 R393 截面直接推到 R395：核对单到 139,352、短链总账到 79,665、"
    "阅读地图到 121,786、导航审计到 77,399、对账页到 7,329（<code>6f1dcac</code>）；"
    "建档 3,269（<code>581045b</code>）。"
)
IL = i.split("\n")
assert IL[126].startswith("    <b>Latest:</b>"), IL[126][:40]
assert IL[126].endswith("（<code>0945dae</code>）。"), IL[126][-40:]
i2 = i.replace(IL[126], IL[126] + SEG, 1)
assert i2 != i

TAIL_OLD = (
    '    分轮记录见第 394 轮 <a href="' + GH + 'round-392.md">round-394</a>。'
)
TAIL_NEW = (
    '    分轮记录见第 396 轮 <a href="' + GH + 'round-396.md">round-396</a>。'
)
assert i2.count(TAIL_OLD) == 1
i_final = i2.replace(TAIL_OLD, TAIL_NEW)

m_out, n_out, i_out = len(m_final.encode()), len(n_final.encode()), len(i_final.encode())
assert m_final.count("<tr><td>391</td>") == 1
assert m_final.count("<tr><td>392</td>") == 1
assert m_final.count("    </table>") == 4
assert n_final.count(C396) == 1 and n_final.count(C395) == 1
assert i_final.count("Round 396 将五份描述型台账") == 1

print("cards", len(C396.encode()), len(C395.encode()), len(C396.encode())+len(C395.encode()))
print("map.html", m_old, "->", m_out, m_out - m_old)
print("now.html", n_old, "->", n_out, n_out - n_old)
print("index.html", i_old, "->", i_out, i_out - i_old)
print("三页合计", m_old + n_old + i_old, "->", m_out + n_out + i_out)
print("十六页合计", 498840, "->", 498840 - (m_old + n_old + i_old) + (m_out + n_out + i_out))

assert m_out == 164316, m_out
assert n_out == 21662, n_out
assert i_out == 76825, i_out

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

MAP.write_text(m_final)
NOW.write_text(n_final)
IDX.write_text(i_final)
print("written")
