#!/usr/bin/env python3
"""Round 399 site payload: map rows 393/394, now 台账句与四卡, index Latest 两段。"""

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
assert m_old == 164316, m_old
assert n_old == 21662, n_old
assert i_old == 76825, i_old

# ---------- map.html ----------
HEAD_OLD = "表已排到第 392 行"
HEAD_NEW = "表已排到第 394 行"
assert m.count(HEAD_OLD) == 1
m2 = m.replace(HEAD_OLD, HEAD_NEW)

CHAIN_OLD = "第 391 行是 Round 395 补的，第 392 行是 Round 396 补的，"
CHAIN_NEW = CHAIN_OLD + "第 393 行是 Round 397 补的，第 394 行是 Round 398 补的，"
assert m2.count(CHAIN_OLD) == 1
m2 = m2.replace(CHAIN_OLD, CHAIN_NEW)

ROW393 = (
    "<tr><td>393</td><td><code>docs/ci/r397-index.py</code>、<code>docs/ci/r397-site.py</code>、"
    "<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、"
    "<code>docs/rounds/round-397.md</code></td><td>只将 R395、R396 两轮欠下的索引与站点两笔补齐："
    "索引两页到 202,640 与 192,497（<code>c00283a</code>）、站点三页到 164,316 / 21,662 / 76,825"
    "（<code>ced4258</code>），<code>map.html</code> 补第 391、392 行、<code>now.html</code> 四卡换 396–393；"
    "十六页合计 498,840 → 500,737，首次破五十万；建档 3,143（<code>77fff27</code>）</td></tr>"
)
ROW394 = (
    "<tr><td>394</td><td><code>docs/ci/r398-ledger-a.py</code>、<code>docs/ci/r398-ledger-b.py</code>、"
    "<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、"
    "<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、"
    "<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-398.md</code></td><td>"
    "只将五份描述型台账从 R395 截面一步推到 R397：核对单到 141,520（新起 <code>### Round 397</code> 章）、"
    "短链总账到 80,075、阅读地图到 122,317、导航审计到 78,291、对账页到 7,402；"
    "五文件一笔落库（<code>54910cf</code>）；建档 3,709（<code>799c8ef</code>）</td></tr>"
)

ML = m2.split("\n")
tclose = [k for k in range(len(ML)) if ML[k] == "    </table>" and ML[k - 1].startswith("<tr><td>392</td>")]
assert len(tclose) == 1, tclose
tc = tclose[0]
m_final = "\n".join(ML[:tc] + [ROW393, ROW394] + ML[tc:])

# ---------- now.html ----------
STEP_OLD = "round-396.md</code>（R36 起共三百六十份）"
STEP_NEW = "round-398.md</code>（R36 起共三百六十二份）"
assert n.count(STEP_OLD) == 1
n2 = n.replace(STEP_OLD, STEP_NEW)

TAIL_OLD_N = "（二百四十一条、二十万二千六百四十字节，已排到第 393 行）"
TAIL_NEW_N = "（二百四十三条、二十万四千五百九十六字节，已排到第 395 行）"
assert n2.count(TAIL_OLD_N) == 1
n2 = n2.replace(TAIL_OLD_N, TAIL_NEW_N)

C398 = (
    '<li><a class="round" href="' + GH + 'round-398.md"><b>Round 398</b>\u3000'
    "将五份描述型台账从 R395 截面直接推到 R397：核对单到 141,520（新起 <code>### Round 397</code> 章）、"
    "短链总账到 80,075、阅读地图到 122,317、导航审计到 78,291、对账页到 7,402，"
    "五文件一笔落库（<code>54910cf</code>）；建档 3,709（<code>799c8ef</code>）。</a></li>"
)
C397 = (
    '<li><a class="round" href="' + GH + 'round-397.md"><b>Round 397</b>\u3000'
    "将 R395、R396 两轮欠下的索引与站点两笔补齐：索引两页到 202,640 与 192,497（<code>c00283a</code>）、"
    "站点三页到 164,316 / 21,662 / 76,825（<code>ced4258</code>），<code>map.html</code> 补第 391、392 行、"
    "<code>now.html</code> 四卡换 396–393；十六页合计 498,840 → 500,737，首次破五十万；"
    "建档 3,143（<code>77fff27</code>）。</a></li>"
)

NL = n2.split("\n")
assert NL[106].startswith('<li><a class="round" href="' + GH + 'round-396.md"'), NL[106][:60]
assert NL[107].startswith('<li><a class="round" href="' + GH + 'round-395.md"'), NL[107][:60]
assert NL[108].startswith('<li><a class="round" href="' + GH + 'round-394.md"'), NL[108][:60]
assert NL[109].startswith('<li><a class="round" href="' + GH + 'round-393.md"'), NL[109][:60]
assert NL[110] == "    </ul>", repr(NL[110])
n_final = "\n".join(NL[:106] + [C398, C397, NL[106], NL[107]] + NL[110:])

# ---------- index.html ----------
SEG = (
    " Round 397 将 R395、R396 两轮欠下的索引与站点两笔补齐：索引两页到 202,640 与 192,497"
    "（<code>c00283a</code>）、站点三页到 164,316 / 21,662 / 76,825（<code>ced4258</code>），"
    "<code>map.html</code> 补第 391、392 行、<code>now.html</code> 四卡换 396–393；"
    "十六页合计 498,840 → 500,737，首次破五十万；建档 3,143（<code>77fff27</code>）。"
    " Round 398 将五份描述型台账从 R395 截面直接推到 R397：核对单到 141,520、短链总账到 80,075、"
    "阅读地图到 122,317、导航审计到 78,291、对账页到 7,402（<code>54910cf</code>）；"
    "建档 3,709（<code>799c8ef</code>）。"
)
IL = i.split("\n")
assert IL[126].startswith("    <b>Latest:</b>"), IL[126][:40]
assert IL[126].endswith("（<code>581045b</code>）。"), IL[126][-40:]
i2 = i.replace(IL[126], IL[126] + SEG, 1)
assert i2 != i

TAIL_OLD = '    分轮记录见第 396 轮 <a href="' + GH + 'round-396.md">round-396</a>。'
TAIL_NEW = '    分轮记录见第 398 轮 <a href="' + GH + 'round-398.md">round-398</a>。'
assert i2.count(TAIL_OLD) == 1
i_final = i2.replace(TAIL_OLD, TAIL_NEW)

m_out, n_out, i_out = len(m_final.encode()), len(n_final.encode()), len(i_final.encode())
assert m_final.count("<tr><td>393</td>") == 1
assert m_final.count("<tr><td>394</td>") == 1
assert m_final.count("    </table>") == 4
assert n_final.count(C398) == 1 and n_final.count(C397) == 1
assert i_final.count("Round 398 将五份描述型台账") == 1

print("cards", len(C398.encode()), len(C397.encode()), len(C398.encode()) + len(C397.encode()))
print("map.html", m_old, "->", m_out, m_out - m_old)
print("now.html", n_old, "->", n_out, n_out - n_old)
print("index.html", i_old, "->", i_out, i_out - i_old)
print("三页合计", m_old + n_old + i_old, "->", m_out + n_out + i_out)
print("十六页合计", 500737, "->", 500737 - (m_old + n_old + i_old) + (m_out + n_out + i_out))

assert m_out == 165661, m_out
assert n_out == 21732, n_out
assert i_out == 77477, i_out

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

MAP.write_text(m_final)
NOW.write_text(n_final)
IDX.write_text(i_final)
print("written")
