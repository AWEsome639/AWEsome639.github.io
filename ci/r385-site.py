"""Round 385 · 站点三页接上 Round 383、Round 384 两轮。

map.html 补第 379、380 两行并把表后句首句数字与链尾推到第 380 行；
now.html 四卡换 384–381、台账句推到 `round-384.md` / 三百四十八份 / 第 381 行；
index.html 的 `Latest` 续 R383、R384 两段，尾句推到第 384 轮。
字节用 len(s.encode())，改前先存再写盘。
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "map.html"
NOW = ROOT / "now.html"
INDEX = ROOT / "index.html"

map_old = len(MAP.read_bytes())
now_old = len(NOW.read_bytes())
idx_old = len(INDEX.read_bytes())

M = MAP.read_text().split("\n")
N = NOW.read_text().split("\n")
I = INDEX.read_text().split("\n")

MAPROW379 = (
    '<tr><td>379</td><td><code>docs/ci/r383-index.py</code>、<code>docs/ci/r383-site.py</code>、'
    '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>map.html</code>、'
    '<code>now.html</code>、<code>index.html</code>、<code>docs/rounds/round-383.md</code></td>'
    '<td>将 R381、R382 两轮欠下的索引与站点两笔补齐：索引两页到 189,470 与 185,770、'
    '份数句到三百四十四份；站点三页到 155,130 / 21,640 / 72,486，'
    '表后句首句数字与链尾一并推到第 378 行；两笔数据落库（<code>681bd37</code> / <code>1c1ca8f</code>）；'
    '建档 2,810（<code>b680158</code>）</td></tr>'
)

MAPROW380 = (
    '<tr><td>380</td><td><code>docs/ci/r384-ledger-a.py</code>、<code>docs/ci/r384-ledger-b.py</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-384.md</code></td>'
    '<td>只将五份描述型台账从 R381 截面一步推到 R383：核对单到 126,433、短链总账到 75,656、'
    '阅读地图到 118,149、导航审计到 72,058、对账页到 6,891；五文件一笔落库（<code>1639415</code>）；'
    '建档 2,969（<code>afbc8ee</code>）</td></tr>'
)

HEAD_OLD = "表已排到第 378 行"
HEAD_NEW = "表已排到第 380 行"

CHAIN_OLD = "第 377 行是 Round 381 补的，第 378 行是 Round 382 补的，落点与一句话"
CHAIN_NEW = (
    "第 377 行是 Round 381 补的，第 378 行是 Round 382 补的，"
    "第 379 行是 Round 383 补的，第 380 行是 Round 384 补的，落点与一句话"
)

LEDGER_OLD = (
    "      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，"
    "现写到 <code>round-382.md</code>（R36 起共三百四十六份），另有一份主索引和一份 153 起的补记"
    "（二百二十七条、十八万九千四百七十字节，已排到第 379 行）；主台账从 Round 1 记到 Round 35，"
    "拆分计划已经写在索引的末尾。</span></li>"
)

LEDGER_NEW = (
    "      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，"
    "现写到 <code>round-384.md</code>（R36 起共三百四十八份），另有一份主索引和一份 153 起的补记"
    "（二百二十九条、十九万一千三百零一字节，已排到第 381 行）；主台账从 Round 1 记到 Round 35，"
    "拆分计划已经写在索引的末尾。</span></li>"
)

CARD384 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-384.md">'
    "<b>Round 384</b>　将五份描述型台账从 R381 截面直接推到 R383：核对单到 126,433、短链总账到 75,656、"
    "阅读地图到 118,149、导航审计到 72,058、对账页到 6,891，五文件一笔落库（<code>1639415</code>）；"
    "建档 2,969（<code>afbc8ee</code>）。</a></li>"
)

CARD383 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-383.md">'
    "<b>Round 383</b>　将 R381、R382 两轮欠下的索引与站点两笔补齐：索引两页到 189,470 与 185,770"
    "（<code>681bd37</code>）、站点三页到 155,130 / 21,640 / 72,486（<code>1c1ca8f</code>），"
    "<code>map.html</code> 补第 377、378 行、<code>now.html</code> 四卡换 382–379；十六页合计 487,190；"
    "建档 2,810（<code>b680158</code>）。</a></li>"
)

LATEST_OLD_TAIL = "建档 2,363（<code>f988d4</code>）。"
LATEST_ADD = (
    " Round 383 将 R381、R382 两轮欠下的索引与站点两笔补齐：索引两页到 189,470 与 185,770"
    "（<code>681bd37</code>）、站点三页到 155,130 / 21,640 / 72,486（<code>1c1ca8f</code>），"
    "<code>map.html</code> 补第 377、378 行、<code>now.html</code> 四卡换 382–379；十六页合计 487,190；"
    "建档 2,810（<code>b680158</code>）。"
    " Round 384 将五份描述型台账从 R381 截面直接推到 R383：核对单到 126,433、短链总账到 75,656、"
    "阅读地图到 118,149、导航审计到 72,058、对账页到 6,891（<code>1639415</code>）；"
    "建档 2,969（<code>afbc8ee</code>）。"
)

ROUND_LINE_OLD = (
    "    分轮记录见第 382 轮 "
    '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-382.md">round-382</a>。'
)
ROUND_LINE_NEW = (
    "    分轮记录见第 384 轮 "
    '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-384.md">round-384</a>。'
)

# —— map.html ——
p = next(i for i, l in enumerate(M) if l.startswith("<tr><td>378</td>"))
assert M[p].startswith("<tr><td>378</td><td><code>docs/ci/r382-ledger-a.py</code>"), M[p][:60]
assert M[p + 1] == "    </table>", M[p + 1]
assert M[p + 2].count(HEAD_OLD) == 1 and M[p + 2].count(CHAIN_OLD) == 1, "表后句锚点不唯一"
assert sum(1 for l in M if "<tr><td>" in l) == 390

M[p + 2] = M[p + 2].replace(HEAD_OLD, HEAD_NEW).replace(CHAIN_OLD, CHAIN_NEW)
assert HEAD_NEW in M[p + 2] and CHAIN_NEW in M[p + 2], "表后句改写未生效"
M[p + 1:p + 1] = [MAPROW379, MAPROW380]
assert sum(1 for l in M if "<tr><td>" in l) == 392
assert "表已排到第 378 行" not in "\n".join(M)

# —— now.html ——
li = next(i for i, l in enumerate(N) if l.startswith("      <li><b>台账</b><span>"))
assert N[li] == LEDGER_OLD, "台账句原文不匹配"

cards = [i for i, l in enumerate(N) if l.startswith('<li><a class="round" href=')]
assert len(cards) == 4 and cards == list(range(cards[0], cards[0] + 4)), cards
assert "round-382.md" in N[cards[0]] and "round-381.md" in N[cards[1]]
assert "round-380.md" in N[cards[2]] and "round-379.md" in N[cards[3]]

N[li] = LEDGER_NEW
N[cards[0]:cards[0] + 4] = [CARD384, CARD383, N[cards[0]], N[cards[1]]]

# —— index.html ——
g = next(i for i, l in enumerate(I) if l.startswith("    <b>Latest:</b>"))
assert I[g].endswith(LATEST_OLD_TAIL), I[g][-40:]
I[g] = I[g] + LATEST_ADD
r = next(i for i, l in enumerate(I) if ROUND_LINE_OLD in l)
I[r] = ROUND_LINE_NEW
assert I[-1] == "" and I[-2] == "</html>" and I[-3] == "</body>" and I[-4] == "</div>"

mt = "\n".join(M)
nt = "\n".join(N)
it = "\n".join(I)

map_new = len(mt.encode())
now_new = len(nt.encode())
idx_new = len(it.encode())
print("map.html  %d -> %d (+%d)" % (map_old, map_new, map_new - map_old))
print("now.html  %d -> %d (+%d)" % (now_old, now_new, now_new - now_old))
print("index.html %d -> %d (+%d)" % (idx_old, idx_new, idx_new - idx_old))
print("三页合计 %d -> %d" % (249256, map_new + now_new + idx_new))
print("十六页合计 %d -> %d" % (487190, 487190 - 249256 + map_new + now_new + idx_new))

MAP.write_text(mt)
NOW.write_text(nt)
INDEX.write_text(it)
