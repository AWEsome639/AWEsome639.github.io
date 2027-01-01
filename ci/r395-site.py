#!/usr/bin/env python3
"""Round 395 site payload: map rows 389 (R393) and 390 (R394), now ledger sentence and four cards, index Latest."""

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
assert (m_old, n_old, i_old) == (161784, 21668, 75581), (m_old, n_old, i_old)

ML = m.split("\n")

# --- map.html：第 385–388 行在 M[562]–M[565]，</table> 在 M[566] ---
assert ML[566].strip() == "</table>", repr(ML[566])
assert ML[565].startswith("<tr><td>388</td>"), ML[565][:40]
assert ML[562].startswith("<tr><td>385</td>"), ML[562][:40]

ROW389 = (
    "<tr><td>389</td><td><code>docs/ci/r393-index.py</code>、<code>docs/ci/r393-site.py</code>、"
    "<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、"
    "<code>docs/rounds/round-393.md</code></td>"
    "<td>只将 R391、R392 两轮欠下的索引与站点补齐：索引两页到 198,792 与 190,554"
    "（<code>0b85195</code>）、站点三页到 161,784 / 21,668 / 75,581（<code>8bec050</code>），"
    "<code>map.html</code> 补第 387、388 行、<code>now.html</code> 四卡换 392–389；"
    "十六页合计 496,967；建档 3,305（<code>6062f57</code>）</td></tr>"
)

ROW390 = (
    "<tr><td>390</td><td><code>docs/ci/r394-ledger-a.py</code>、<code>docs/ci/r394-ledger-b.py</code>、"
    "<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、"
    "<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、"
    "<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-394.md</code></td>"
    "<td>只将五份描述型台账从 R391 截面一步推到 R393：核对单到 137,026、短链总账到 78,885、"
    "阅读地图到 121,321、导航审计到 76,433、对账页到 7,256；五文件一笔落库（<code>d896b81</code>）；"
    "建档 3,714（<code>0945dae</code>）</td></tr>"
)

m_new = "\n".join(ML[:566] + [ROW389, ROW390] + ML[566:])

# 表后句：先换首句数字与链尾，再复核
assert m_new.count("表已排到第 388 行") == 1
m_new = m_new.replace("表已排到第 388 行", "表已排到第 390 行")
CHAIN_OLD = "第 387 行是 Round 391 补的，第 388 行是 Round 392 补的，"
CHAIN_NEW = CHAIN_OLD + "第 389 行是 Round 393 补的，第 390 行是 Round 394 补的，"
assert m_new.count(CHAIN_OLD) == 1
m_new = m_new.replace(CHAIN_OLD, CHAIN_NEW)

# --- now.html：台账句与四卡 ---
assert n.count("现写到 <code>round-392.md</code>（R36 起共三百五十六份）") == 1
n_new = n.replace(
    "现写到 <code>round-392.md</code>（R36 起共三百五十六份）",
    "现写到 <code>round-394.md</code>（R36 起共三百五十八份）",
)
assert n_new.count("二百三十七条、十九万八千七百九十二字节，已排到第 389 行") == 1
n_new = n_new.replace(
    "二百三十七条、十九万八千七百九十二字节，已排到第 389 行",
    "二百三十九条、二十万零六百八十二字节，已排到第 391 行",
)

NL = n_new.split("\n")
cards = [k for k in range(len(NL)) if NL[k].startswith('<li><a class="round"')]
assert len(cards) == 4, cards
assert cards == [106, 107, 108, 109], cards


def card(nm, body, width_hint):
    return (
        '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
        f'round-{nm}.md"><b>Round {nm}</b>\u3000' + body + "</a></li>"
    )


CARD394 = card(
    394,
    "将五份描述型台账从 R391 截面直接推到 R393：核对单到 137,026、短链总账到 78,885、"
    "阅读地图到 121,321、导航审计到 76,433、对账页到 7,256，五文件一笔落库（<code>d896b81</code>）；"
    "建档 3,714（<code>0945dae</code>）。",
    402,
)
CARD393 = card(
    393,
    "将 R391、R392 两轮欠下的索引与站点两笔补齐：索引两页到 198,792 与 190,554（<code>0b85195</code>）、"
    "站点三页到 161,784 / 21,668 / 75,581（<code>8bec050</code>），<code>map.html</code> 补第 387、388 行、"
    "<code>now.html</code> 四卡换 392–389；十六页合计 495,016 → 496,967；建档 3,305（<code>6062f57</code>）。",
    495,
)
CARD392 = card(
    392,
    "将五份描述型台账从 R389 截面直接推到 R391：核对单到 134,867、短链总账到 78,258、"
    "阅读地图到 120,952、导航审计到 75,486、对账页到 7,183，五文件一笔落库（<code>14f7b8d</code>）；"
    "建档 2,904（<code>4258ed3</code>）。",
    402,
)
CARD391 = card(
    391,
    "将 R389、R390 两轮欠下的索引与站点两笔补齐：索引两页到 196,896 与 189,590（<code>7b6b4b9</code>）、"
    "站点三页到 160,452 / 21,668 / 74,962（<code>9120db7</code>），<code>map.html</code> 补第 387、388 行、"
    "<code>now.html</code> 四卡换 392–389；十六页合计 493,068 → 495,016；建档 3,211（<code>ae68cbd</code>）。",
    495,
)

n_final = "\n".join(NL[:106] + [CARD394, CARD393, CARD392, CARD391] + NL[110:])

# --- index.html：Latest 续两段，尾句改指 394 ---
TAIL_OLD = "；建档 2,904（<code>4258ed3</code>）。"
assert i.count(TAIL_OLD) == 1
SEG = (
    " Round 393 将 R391、R392 两轮欠下的索引与站点补齐：索引两页到 198,792 与 190,554"
    "（<code>0b85195</code>）、站点三页到 161,784 / 21,668 / 75,581（<code>8bec050</code>），"
    "<code>map.html</code> 补第 387、388 行、<code>now.html</code> 四卡换 392–389；十六页合计 496,967；"
    "建档 3,305（<code>6062f57</code>）。 Round 394 将五份描述型台账从 R391 截面直接推到 R393："
    "核对单到 137,026、短链总账到 78,885、阅读地图到 121,321、导航审计到 76,433、对账页到 7,256"
    "（<code>d896b81</code>）；建档 3,714（<code>0945dae</code>）。"
)
i_new = i.replace(TAIL_OLD, TAIL_OLD + SEG)
assert i_new.count("第 392 轮") == 1
i_new = i_new.replace("第 392 轮", "第 394 轮")
i_new = i_new.replace("round-392</a>。", "round-394</a>。")

m_out, n_out, i_out = len(m_new.encode()), len(n_final.encode()), len(i_new.encode())

assert m_new.count("<tr><td>") == 402, m_new.count("<tr><td>")
assert m_new.count("表已排到第 390 行") == 1
assert m_new.count("第 390 行是 Round 394 补的，") == 1
assert n_final.count("round-394.md") == 2  # 台账句 + 首卡
assert n_final.count("三百五十八份") == 1
assert i_new.count("Round 394 将五份描述型台账") == 1
assert i_new.count("round-394</a>") == 1
assert m_new.endswith("</body>\n</html>\n")
assert n_final.endswith("</body>\n</html>\n")
assert i_new.endswith("</body>\n</html>\n")

print("map.html", m_old, "->", m_out, m_out - m_old)
print("now.html", n_old, "->", n_out, n_out - n_old)
print("index.html", i_old, "->", i_out, i_out - i_old)

assert m_out == 163047, m_out
assert n_out == 21665, n_out
assert i_out == 76194, i_out

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

MAP.write_text(m_new)
NOW.write_text(n_final)
IDX.write_text(i_new)
print("written")
