import io, subprocess

def rd(p):
    return io.open(p, encoding="utf-8").read()

def wr(p, s):
    io.open(p, "w", encoding="utf-8", newline="").write(s)

def rep(s, a, b, n=1):
    assert s.count(a) == n, "anchor %r count=%d" % (a[:40], s.count(a))
    return s.replace(a, b, n)

BASE = "https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/"

ROW = "<tr><td>296</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/how-a-round-works.md</code>、<code>docs/rounds/round-296.md</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 295 行、主索引份数到二百六十份，补记页 85,117、主索引 103,380；表后另开一份方法页，讲一刻钟里只做哪四件事、四份台账为何分两支、怎么判提交真落地；站点三页一笔到 80,028 / 22,041 / 27,894，Now 四卡换 292–295、台账句到一百四十六行、八万五千一百十七字节；四份描述型台账分两支收口到十六页合计 367,897；建档 4,040，方法页 2,735</td></tr>"

s = rd("map.html")
L = s.split("\n")
idx = [k for k, x in enumerate(L) if x.startswith("<tr><td>295</td>")]
assert len(idx) == 1, "map row 295 count=%d" % len(idx)
i = idx[0]
assert L[i + 1].strip() == "</table>", "map row 295 not last: %r" % L[i + 1][:40]
L.insert(i + 1, ROW)
s = "\n".join(L)
s = rep(s, "表已排到第 295 行", "表已排到第 296 行")
s = rep(s, "第 295 行是 Round 296 补的，", "第 295 行是 Round 296 补的，第 296 行是 Round 297 补的，")
assert s.count("<tr><td>296</td>") == 1
assert s.count("</table>") == 4
wr("map.html", s)

s = rd("now.html")
s = rep(s, "现写到 <code>round-295.md</code>（R36 起共二百六十份）", "现写到 <code>round-296.md</code>（R36 起共二百六十一份）")
s = rep(s, "一百四十六行、八万五千一百十七字节，已排到第 295 行", "一百四十七行、八万六千三百九十六字节，已排到第 296 行")

CARD = ("<li><a class=\"round\" href=\"" + BASE + "round-296.md\"><b>Round 296</b>　"
        "索引两页接上第 295 行、份数句到二百六十份（<code>ff7d8cf</code>）；"
        "另开一份方法页讲一刻钟里的次序与两支台账，2,735（<code>e2b5f2e</code>）；"
        "站点三页一笔到 80,028 / 22,041 / 27,894（<code>4af767e</code>）；"
        "四份台账分两支收口到 367,897（<code>148de4a</code> / <code>9a2a7b2</code>）；"
        "建档 4,040（<code>9293815</code>）。</li>")

L = s.split("\n")
idx = [k for k, x in enumerate(L) if BASE + "round-292.md" in x]
assert len(idx) == 1, "card 292 count=%d" % len(idx)
assert L[idx[0]].lstrip().startswith("<li>"), "card 292 not a card line"
del L[idx[0]]
idx = [k for k, x in enumerate(L) if "<b>Round 295</b>" in x]
assert len(idx) == 1, "card 295 count=%d" % len(idx)
L.insert(idx[0], CARD)
s = "\n".join(L)
assert s.count("class=\"round\"") == 4
assert s.count("round-292.md") == 0
assert s.count("round-296.md") == 2
assert s.count("<b>Round 296</b>") == 1
wr("now.html", s)

s = rd("index.html")
TAIL = "第六节轮次表补第 294 行。"
NEW = (" R296 站点三页一笔（`4af767e`）：map 接上第 295 行、到 80,028，now 四卡换 292–295、到 22,041，"
       "首页 `Latest` 补 R295 一段、到 27,894；主页索引两页接上第 295 行、到 85,117 与 103,380（`ff7d8cf`），"
       "四份描述型台账分两支收口到 367,897（`148de4a` / `9a2a7b2`），另开一份方法页 "
       "`docs/rounds/how-a-round-works.md` 2,735（`e2b5f2e`），建档 4,040（`9293815`）；第六节轮次表补第 295 行。")
s = rep(s, TAIL, TAIL + NEW)
OLD = "分轮记录见第 295 轮 <a href=\"https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-295.md\">round-295</a>。"
NEW2 = "分轮记录见第 296 轮 <a href=\"https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-296.md\">round-296</a>。"
s = rep(s, OLD, NEW2)
assert s.count("round-296") >= 2
wr("index.html", s)

subprocess.check_call(["git", "add", "map.html", "now.html", "index.html"])
subprocess.check_call(["git", "commit", "-m", "site: rounds to 296"])
subprocess.check_call(["git", "push", "origin", "main"])
