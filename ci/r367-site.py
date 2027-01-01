#!/usr/bin/env python3
"""Round 367: 站点三页一笔（map 补第 363 行、now 换 366–363 四卡、首页续 R366 一段）。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "map.html"
NOW = ROOT / "now.html"
IDX = ROOT / "index.html"

ROW363 = (
    "<tr><td>363</td><td><code>docs/ci/</code>、<code>docs/publish-checks.md</code>、"
    "<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、"
    "<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、"
    "<code>docs/rounds/round-366.md</code></td><td>补 R365 欠下的索引与站点两笔，"
    "再把五份台账一次推到本轮现量：索引两页到 173,520 与 177,624（份数句到三百二十七份）；"
    "站点三页到 148,259 / 21,884 / 67,173（map 补第 362 行、now 四卡换 365–360、"
    "首页续 R364 与 R365 两段）；五份台账到 114,154 / 69,736 / 112,134 / 66,085 / 6,234，"
    "十六页合计 475,250；三支 runner 各跑一支载荷、数据三笔落库（<code>323fb9d</code> / "
    "<code>62cdcd4</code> / <code>dd23786</code>）；建档 3,475（<code>691139b</code>）</td></tr>"
)

CARD366 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
    'round-366.md"><b>Round 366</b>　补 R365 欠下的索引与站点两笔，再将五份台账推到本轮现量：'
    "索引两页到 173,520 与 177,624（<code>323fb9d</code>），站点三页到 148,259 / 21,884 / 67,173"
    "（<code>62cdcd4</code>），五份台账到 114,154 / 69,736 / 112,134 / 66,085 / 6,234"
    "（<code>dd23786</code>）；十六页合计 475,250；建档 3,475（<code>691139b</code>）。</li>"
)

SEG366 = (
    " Round 366 补 R365 欠下的索引与站点两笔，再将五份台账推到本轮现量：索引两页到 173,520 与 177,624"
    "（<code>323fb9d</code>），站点三页到 148,259 / 21,884 / 67,173（<code>62cdcd4</code>），"
    "五份台账到 114,154 / 69,736 / 112,134 / 66,085 / 6,234（<code>dd23786</code>）；"
    "十六页合计 475,250；建档 3,475（<code>691139b</code>）。"
)

old_map, old_now, old_idx = MAP.stat().st_size, NOW.stat().st_size, IDX.stat().st_size

M = MAP.read_text(encoding="utf-8").split("\n")
assert M[539].startswith("<tr><td>362</td>"), M[539][:40]
assert M[540].strip() == "</table>", M[540][:40]
M[540:540] = [ROW363]
assert M[542].startswith('    <p style="margin-top:14px">表已排到第 362 行'), M[542][:60]
assert M[543].startswith('    <p style="margin-top:14px">表已排到第 361 行'), M[543][:60]
assert M[542].count("第 362 行是 Round 366 补的") == 1
M[542] = M[542].replace("表已排到第 362 行", "表已排到第 363 行")
M[542] = M[542].replace(
    "第 362 行是 Round 366 补的，落点与一句话",
    "第 362 行是 Round 366 补的，第 363 行是 Round 367 补的，落点与一句话",
)
assert M[542].count("第 363 行是 Round 367 补的") == 1
M[543] = M[543].replace("表已排到第 361 行", "表已排到第 362 行")
assert M[543].count("第 361 行是 Round 364 补的") == 1
M[543] = M[543].replace(
    "第 361 行是 Round 364 补的，落点与一句话",
    "第 361 行是 Round 364 补的，第 363 行是 Round 367 补的，落点与一句话",
)

N = NOW.read_text(encoding="utf-8").split("\n")
assert "<code>round-365.md</code>（R36 起共三百三十份）" in N[95], N[95][:120]
N[95] = N[95].replace(
    "<code>round-365.md</code>（R36 起共三百三十份）",
    "<code>round-366.md</code>（R36 起共三百三十一份）",
)
assert "（二百一十条、十七万三千五百二十字节，已排到第 362 行）" in N[95]
N[95] = N[95].replace(
    "（二百一十条、十七万三千五百二十字节，已排到第 362 行）",
    "（二百一十一条、十七万四千九百二十三字节，已排到第 363 行）",
)
assert N[105].strip() == '<ul class="now">', N[105][:40]
assert "round-365.md" in N[106] and "<b>Round 365</b>" in N[106], N[106][:120]
N[106:106] = [CARD366]
gone = [i for i, l in enumerate(N) if "rounds/round-360.md" in l]
assert len(gone) == 1, gone
del N[gone[0]]
assert sum(1 for l in N if 'class="round" href' in l) == 4
assert "round-366.md" in N[106] and "round-365.md" in N[107], (N[106][:60], N[107][:60])

I = IDX.read_text(encoding="utf-8").split("\n")
assert I[126].endswith("建档 3,190（<code>4f6cc6a</code>）。"), I[126][-60:]
assert I[126].count("Round 366") == 0
I[126] = I[126] + SEG366
assert I[126].count("Round 366") == 1

MAP.write_text("\n".join(M), encoding="utf-8")
NOW.write_text("\n".join(N), encoding="utf-8")
IDX.write_text("\n".join(I), encoding="utf-8")

print("map   %d -> %d" % (old_map, MAP.stat().st_size))
print("now   %d -> %d" % (old_now, NOW.stat().st_size))
print("index %d -> %d" % (old_idx, IDX.stat().st_size))
print("row363 %d / card %d / seg %d" % (len(ROW363.encode()), len(CARD366.encode()), len(SEG366.encode())))

if os.environ.get("DRY"):
    sys.exit(0)
