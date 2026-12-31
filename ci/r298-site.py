import io, subprocess

def rd(p):
    return io.open(p, encoding="utf-8").read()

def wr(p, s):
    io.open(p, "w", encoding="utf-8", newline="").write(s)

def rep(s, a, b, n=1):
    assert s.count(a) == n, "anchor %r count=%d" % (a[:40], s.count(a))
    return s.replace(a, b, n)

# ---- map.html
MROW = '<tr><td>297</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-297.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 296 行、补记页到 86,390、主索引 104,031、份数句到二百六十一份；方法页的入口接上这两页，不再是一页孤岛；站点三页一笔到 80,959 / 22,067 / 28,359，Now 四卡换 293–296、台账句到一百四十七行、八万六千三百九十字节，另有 `33dcbe4` 一笔订正 Now 自报的字节；四份描述型台账分两支收口到十六页合计 369,319；建档 3,793</td></tr>'

p = "map.html"
s = rd(p)
L = s.split("\n")
idx = [k for k, x in enumerate(L) if x.startswith("<tr><td>296</td>")]
assert len(idx) == 1, "map row 296 count=%d" % len(idx)
i = idx[0]
assert L[i + 1].strip() == "</table>", "row 296 not last: %r" % L[i + 1][:40]
L.insert(i + 1, MROW)
s = "\n".join(L)
assert s.count("<tr><td>297</td>") == 1
s = rep(s, "表已排到第 296 行", "表已排到第 297 行")
s = rep(s, "第 296 行是 Round 297 补的，", "第 296 行是 Round 297 补的，第 297 行是 Round 298 补的，")
wr(p, s)

# ---- now.html
p = "now.html"
s = rd(p)
s = rep(s, "<code>round-296.md</code>（R36 起共二百六十一份），另有一份主索引和一份 153 起的补记（一百四十七行、八万六千三百九十字节，已排到第 296 行）",
        "<code>round-297.md</code>（R36 起共二百六十二份），另有一份主索引和一份 153 起的补记（一百四十八行、八万七千八百三十九字节，已排到第 297 行）")
CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-297.md"><b>Round 297</b>\u3000索引两页接上第 296 行、份数句到二百六十一份（<code>0371180</code>），方法页入口接上两页；四份描述型台账分两支收口到 369,319（<code>eed4ac8</code> / <code>3517ac9</code>）；站点两笔到 80,959 / 22,067 / 28,359（<code>3e4eebc</code> / <code>33dcbe4</code>）；建档 3,793（<code>ca09bdf</code>）。</li>'
L = s.split("\n")
idx = [k for k, x in enumerate(L) if 'round-293.md' in x and '<b>Round 293</b>' in x]
assert len(idx) == 1, "card 293 count=%d" % len(idx)
del L[idx[0]]
idx = [k for k, x in enumerate(L) if '<b>Round 296</b>' in x]
assert len(idx) == 1, "card 296 count=%d" % len(idx)
assert L[idx[0]].startswith("<li>"), "card 296 indent unexpected"
L.insert(idx[0], CARD)
s = "\n".join(L)
assert s.count('<b>Round 297</b>') == 1 and s.count('<b>Round 293</b>') == 0
assert s.count('round-297.md') == 2
wr(p, s)

# ---- index.html
p = "index.html"
s = rd(p)
R297 = " R297 站点两笔（`3e4eebc` / `33dcbe4`）：map 接上第 296 行、到 80,959，now 四卡换 293–296、到 22,067，首页 `Latest` 补 R296 一段、到 28,359；主页索引两页接上第 296 行、到 86,390 与 104,031（`0371180`），方法页入口接上两页，四份描述型台账分两支收口到 369,319（`eed4ac8` / `3517ac9`），建档 3,793（`ca09bdf`）；第六节轮次表补第 296 行。"
s = rep(s, "第六节轮次表补第 295 行。", "第六节轮次表补第 295 行。" + R297)
assert s.count("第六节轮次表补第 296 行。") == 1
s = rep(s, "分轮记录见第 296 轮 <a href=\"https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-296.md\">round-296</a>。",
        "分轮记录见第 297 轮 <a href=\"https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-297.md\">round-297</a>。")
wr(p, s)

subprocess.check_call(["git", "add", "map.html", "now.html", "index.html"])
subprocess.check_call(["git", "commit", "-m", "site: round-298 three pages"])
subprocess.check_call(["git", "push", "origin", "main"])
