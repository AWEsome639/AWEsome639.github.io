"""Round 383 · 站点三页接上 Round 381、Round 382 两轮。

map.html 补第 377、378 两行并把表后句首句数字与链尾推到第 378 行；
now.html 四卡换 382–379、台账句推到 `round-382.md` / 三百四十六份 / 第 379 行；
index.html 的 `Latest` 续 R381、R382 两段，尾句推到第 382 轮。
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

MAPROW377 = (
    '<tr><td>377</td><td><code>docs/ci/r381-index.py</code>、<code>docs/ci/r381-site.py</code>、'
    '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>map.html</code>、'
    '<code>now.html</code>、<code>index.html</code>、<code>docs/rounds/round-381.md</code></td>'
    '<td>将 R379、R380 两轮欠下的索引与站点两笔补齐：索引两页到 187,609 与 184,817、'
    '份数句到三百四十二份；站点三页到 153,799 / 21,664 / 71,868，'
    '表后句首句数字与链尾一并推到第 376 行；两笔数据落库（<code>ac86a0e</code> / <code>4729689</code>）；'
    '建档 2,660（<code>61bce4c</code>）</td></tr>'
)

MAPROW378 = (
    '<tr><td>378</td><td><code>docs/ci/r382-ledger-a.py</code>、<code>docs/ci/r382-ledger-b.py</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-382.md</code></td>'
    '<td>只将五份描述型台账从 R379 截面一步推到 R381：核对单到 124,678、短链总账到 75,009、'
    '阅读地图到 117,543、导航审计到 71,209、对账页到 6,818；五文件一笔落库（<code>010e7e1</code>）；'
    '建档 2,363（<code>f988d4</code>）</td></tr>'
)

HEAD_OLD = "表已排到第 376 行"
HEAD_NEW = "表已排到第 378 行"

CHAIN_OLD = "第 375 行是 Round 379 补的，第 376 行是 Round 380 补的，落点与一句话"
CHAIN_NEW = (
    "第 375 行是 Round 379 补的，第 376 行是 Round 380 补的，"
    "第 377 行是 Round 381 补的，第 378 行是 Round 382 补的，落点与一句话"
)

LEDGER_OLD = (
    "      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，"
    "现写到 <code>round-380.md</code>（R36 起共三百四十四份），另有一份主索引和一份 153 起的补记"
    "（二百二十五条、十八万七千六百零九字节，已排到第 377 行）；主台账从 Round 1 记到 Round 35，"
    "拆分计划已经写在索引的末尾。</span></li>"
)

LEDGER_NEW = (
    "      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，"
    "现写到 <code>round-382.md</code>（R36 起共三百四十六份），另有一份主索引和一份 153 起的补记"
    "（二百二十七条、十八万九千四百七十字节，已排到第 379 行）；主台账从 Round 1 记到 Round 35，"
    "拆分计划已经写在索引的末尾。</span></li>"
)

CARD382 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-382.md">'
    "<b>Round 382</b>　将五份描述型台账从 R379 截面直接推到 R381：核对单到 124,678、短链总账到 75,009、"
    "阅读地图到 117,543、导航审计到 71,209、对账页到 6,818，五文件一笔落库（<code>010e7e1</code>）；"
    "建档 2,363（<code>f988d4</code>）。</a></li>"
)

CARD381 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-381.md">'
    "<b>Round 381</b>　将 R379、R380 两轮欠下的索引与站点两笔补齐：索引两页到 187,609 与 184,817"
    "（<code>ac86a0e</code>）、站点三页到 153,799 / 21,664 / 71,868（<code>4729689</code>），"
    "<code>map.html</code> 补第 375、376 行、<code>now.html</code> 四卡换 380–377；十六页合计 485,265；"
    "建档 2,660（<code>61bce4c</code>）。</a></li>"
)

LATEST_OLD_TAIL = "建档 2,351（<code>52ee525</code>）。"
LATEST_ADD = (
    " Round 381 将 R379、R380 两轮欠下的索引与站点两笔补齐：索引两页到 187,609 与 184,817"
    "（<code>ac86a0e</code>）、站点三页到 153,799 / 21,664 / 71,868（<code>4729689</code>），"
    "<code>map.html</code> 补第 375、376 行、<code>now.html</code> 四卡换 380–377；十六页合计 485,265；"
    "建档 2,660（<code>61bce4c</code>）。"
    " Round 382 将五份描述型台账从 R379 截面直接推到 R381：核对单到 124,678、短链总账到 75,009、"
    "阅读地图到 117,543、导航审计到 71,209、对账页到 6,818（<code>010e7e1</code>）；"
    "建档 2,363（<code>f988d4</code>）。"
)

ROUND_LINE_OLD = (
    "    分轮记录见第 380 轮 "
    '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-380.md">round-380</a>。'
)
ROUND_LINE_NEW = (
    "    分轮记录见第 382 轮 "
    '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-382.md">round-382</a>。'
)

# —— map.html ——
p = next(i for i, l in enumerate(M) if l.startswith("<tr><td>376</td>"))
assert M[p].startswith("<tr><td>376</td><td><code>docs/ci/r380-ledger-a.py</code>"), M[p][:60]
assert M[p + 1] == "    </table>", M[p + 1]
assert M[p + 2].count(HEAD_OLD) == 1 and M[p + 2].count(CHAIN_OLD) == 1, "表后句锚点不唯一"
assert sum(1 for l in M if "<tr><td>" in l) == 388

M[p + 2] = M[p + 2].replace(HEAD_OLD, HEAD_NEW).replace(CHAIN_OLD, CHAIN_NEW)
assert HEAD_NEW in M[p + 2] and CHAIN_NEW in M[p + 2], "表后句改写未生效"
M[p + 1:p + 1] = [MAPROW377, MAPROW378]
assert sum(1 for l in M if "<tr><td>" in l) == 390
assert "表已排到第 376 行" not in "\n".join(M)

# —— now.html ——
li = next(i for i, l in enumerate(N) if l.startswith("      <li><b>台账</b><span>"))
assert N[li] == LEDGER_OLD, "台账句原文不匹配"

cards = [i for i, l in enumerate(N) if l.startswith('<li><a class="round" href=')]
assert len(cards) == 4 and cards == list(range(cards[0], cards[0] + 4)), cards
assert "round-380.md" in N[cards[0]] and "round-379.md" in N[cards[1]]
assert "round-378.md" in N[cards[2]] and "round-377.md" in N[cards[3]]

N[li] = LEDGER_NEW
N[cards[0]:cards[0] + 4] = [CARD382, CARD381, N[cards[0]], N[cards[1]]]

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
print("十六页三页合计 %d -> %d" % (153799 + 21664 + 71868, map_new + now_new + idx_new))

MAP.write_text(mt)
NOW.write_text(nt)
INDEX.write_text(it)
