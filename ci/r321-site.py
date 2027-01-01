import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SB = "\u3000"

ROW320 = "<tr><td>320</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-320.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 319 行、补记页到 118,468、主索引 128,145、份数句到二百八十四份；站点三页一笔到 103,742 / 21,787 / 39,831，Now 四卡换 316–319、台账句到一百七十条、十一万八千四百六十八字节；四份描述型台账分两支收口到十六页合计 403,360；建档 3,163；这一轮补上第六节长串里一直缺的第 297 行，第 296 行后面直接跳到第 298 行，几十轮里没人回头看中间</td></tr>"

CARD320 = "<li><a class=\"round\" href=\"https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-320.md\"><b>Round 320</b>" + SB + "索引两页接上第 319 行、份数句到二百八十四份（<code>82a7af2</code>）；站点三页一笔到 103,742 / 21,787 / 39,831（<code>a317df6</code>）；四份描述型台账分两支收口到 403,360（<code>b8747e5</code> / <code>b40297e</code>）；建档 3,163（<code>2ceb686</code>）；另补上 map 长串里一直缺的第 297 行。</li>"

PARA320 = " Round 320 六笔数据，另补两处积了几十轮的旧账：索引两页到 118,468 / 128,145（<code>82a7af2</code>）；站点三页一笔到 103,742 / 21,787 / 39,831（<code>a317df6</code>），map 这一轮长了一千零一十一字节、now 连着五轮往短里走；四份描述型台账分两支收口到 403,360（<code>b8747e5</code> / <code>b40297e</code>），建档 3,163（<code>2ceb686</code>）。另记：表后那串「第 N 行是 Round M 补的」第 297 行缺了几十轮，第 296 行后面直接跳到第 298 行；每轮只往串尾续一句，就没人回头看中间。"

# ---- map.html ----
mp = ROOT / "map.html"
M0 = mp.read_text()
ML = M0.split("\n")
assert ML[496].startswith("<tr><td>319</td>") and ML[496].endswith("</tr>")
assert ML[497] == "    </table>"
ML.insert(497, ROW320)
# 第一段表后句
p1 = ML[499]
assert p1.lstrip().startswith('<p style="margin-top:14px">表已排到第 319 行')
assert p1.count("第 319 行是 Round 320 补的，落点与") == 1
p1 = p1.replace("表已排到第 319 行", "表已排到第 320 行", 1)
p1 = p1.replace("第 319 行是 Round 320 补的，落点与", "第 319 行是 Round 320 补的，第 320 行是 Round 321 补的，落点与", 1)
ML[499] = p1
# 第二段表后句
p2 = ML[500]
assert p2.lstrip().startswith('<p style="margin-top:14px">表已排到第 318 行')
assert p2.count("第 318 行是 Round 319 补的，落点与") == 1
p2 = p2.replace("表已排到第 318 行", "表已排到第 319 行", 1)
p2 = p2.replace("第 318 行是 Round 319 补的，落点与", "第 318 行是 Round 319 补的，第 319 行是 Round 320 补的，落点与", 1)
ML[500] = p2
M1 = "\n".join(ML)
assert M1.count("<table") == 4 and M1.count("</table>") == 4
assert M1.count("<tr><td>320</td>") == 1

# ---- now.html ----
np = ROOT / "now.html"
N0 = np.read_text()
NL = N0.split("\n")
led = NL[95]
assert "round-319.md" in led and "二百八十四份" in led
assert "一百七十条" in led and "十一万八千四百六十八字节" in led and "第 319 行" in led
led = led.replace("round-319.md", "round-320.md", 1)
led = led.replace("二百八十四份", "二百八十五份", 1)
led = led.replace("一百七十条", "一百七十一条", 1)
led = led.replace("十一万八千四百六十八字节", "十二万零一百零七字节", 1)
led = led.replace("第 319 行", "第 320 行", 1)
NL[95] = led
assert "round-320.md" in NL[95] and "二百八十五份" in NL[95]
idx = [i for i in range(len(NL)) if NL[i].strip() == '<ul class="now">']
assert len(idx) == 3
cards = [i for i in idx if "class=\"round\" href" in NL[i + 1]]
assert len(cards) == 1
c0 = cards[0]
assert NL[c0 + 1].count("round-319.md") == 1
assert NL[c0 + 4].count("round-316.md") == 1
NL.insert(c0 + 1, CARD320)
assert NL.count(CARD320) == 1
drop = [i for i, l in enumerate(NL) if 'href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-316.md"' in l]
assert len(drop) == 1
del NL[drop[0]]
N1 = "\n".join(NL)
rounds = [l for l in N1.split("\n") if 'class="round" href' in l]
assert len(rounds) == 4
assert rounds[0].count("round-320.md") == 1 and rounds[3].count("round-317.md") == 1
assert rounds[0].startswith("<li><a class=\"round\" href")

# ---- index.html ----
ip = ROOT / "index.html"
I0 = ip.read_text()
IL = I0.split("\n")
assert IL[126].startswith("    <b>Latest:</b> ")
assert IL[126].endswith("\u3002") and IL[126].endswith("差一轮。")
IL[126] = IL[126] + PARA320
assert IL[128].count("319") == 3
IL[128] = "    分轮记录见第 320 轮 <a href=\"https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-320.md\">round-320</a>\u3002"
I1 = "\n".join(IL)
assert I1.count("分轮记录见第 320 轮") == 1

print("map", len(M0.encode()), "->", len(M1.encode()))
print("now", len(N0.encode()), "->", len(N1.encode()))
print("index", len(I0.encode()), "->", len(I1.encode()))
print("total", len(M1.encode()) + len(N1.encode()) + len(I1.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

mp.write_text(M1)
np.write_text(N1)
ip.write_text(I1)
print("written")
