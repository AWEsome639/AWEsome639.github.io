import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRY = os.environ.get("DRY")

ROWDESC = (
    "索引两页接上第 330 行、补记页到 134,367、主索引 141,870、份数句到二百九十六份；"
    "站点三页一笔到 114,421 / 22,122 / 47,021，Now 四卡换 330–327、台账句到一百八十一条、十三万四千三百六十七字节；"
    "四份描述型台账按逐页现量收口到十六页合计 421,498；建档 4,574；对账页表末补 R331 一行；"
    "两段表后句连着第十轮一起推（330 与 329），差一轮的缺口照旧挂着"
)

m = ROOT / "map.html"
s = m.read_text()
assert len(s.encode()) == 114421, len(s.encode())
L = s.split("\n")
assert sum(1 for l in L if l.startswith("<tr><td>")) == 218
assert sum(1 for l in L if "<table" in l) == 4
i = [k for k, l in enumerate(L) if l.startswith("<tr><td>330</td>")]
assert len(i) == 1, i
j = i[0]
assert L[j].count("round-330.md") == 1
assert L[j + 1] == "    </table>"
parts = L[j].split("</td><td>")
assert len(parts) == 3, len(parts)
files = parts[1].replace("round-330.md", "round-331.md")
ROW = "<tr><td>331</td><td>" + files + "</td><td>" + ROWDESC + "</td></tr>"
L.insert(j + 1, ROW)

p1 = j + 3
assert L[p1].startswith('    <p style="margin-top:14px">表已排到第 330 行'), L[p1][:60]
assert L[p1].count("表已排到第 330 行") == 1
assert L[p1].count("第 330 行是 Round 331 补的，落点与一句话都取自各轮自己的档案") == 1
L[p1] = L[p1].replace("表已排到第 330 行", "表已排到第 331 行")
L[p1] = L[p1].replace(
    "第 330 行是 Round 331 补的，落点与一句话都取自各轮自己的档案",
    "第 330 行是 Round 331 补的，第 331 行是 Round 332 补的，落点与一句话都取自各轮自己的档案",
)
assert L[p1].count("第 331 行是 Round 332 补的") == 1

p2 = p1 + 1
assert L[p2].startswith('    <p style="margin-top:14px">表已排到第 329 行'), L[p2][:60]
assert L[p2].count("第 329 行是 Round 330 补的，落点与一句话都取自各轮自己的档案") == 1
L[p2] = L[p2].replace("表已排到第 329 行", "表已排到第 330 行")
L[p2] = L[p2].replace(
    "第 329 行是 Round 330 补的，落点与一句话都取自各轮自己的档案",
    "第 329 行是 Round 330 补的，第 330 行是 Round 331 补的，落点与一句话都取自各轮自己的档案",
)
out = "\n".join(L)
assert out.count("<tr><td>") == 343
assert sum(1 for l in L if l.startswith("<tr><td>")) == 219
assert out.count("<tr><td>331</td>") == 1
assert out.count("round-331.md") == 1
print("map", len(s.encode()), "->", len(out.encode()), "row", len(ROW.encode()))

n = ROOT / "now.html"
t = n.read_text()
assert len(t.encode()) == 22122, len(t.encode())
N = t.split("\n")
led = N[95]
assert led.count("round-330.md") == 1
assert led.count("二百九十五份") == 1
assert led.count("一百八十一条") == 1
assert led.count("十三万四千三百六十七字节") == 1
assert led.count("已排到第 330 行") == 1
N[95] = (
    led.replace("round-330.md", "round-331.md")
    .replace("二百九十五份", "二百九十六份")
    .replace("一百八十一条", "一百八十二条")
    .replace("十三万四千三百六十七字节", "十三万五千八百八十二字节")
    .replace("已排到第 330 行", "已排到第 331 行")
)
ul = [k for k, l in enumerate(N) if l.strip() == '<ul class="now">']
assert len(ul) == 3, ul
k105 = [k for k in ul if N[k + 1].lstrip().startswith('<li><a class="round" href')]
assert len(k105) == 1, k105
k = k105[0]
assert N[k + 1].count("round-330.md") == 1
CARD = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-331.md">'
    "<b>Round 331</b>\u3000索引两页接上第 330 行、份数句到二百九十六份（<code>40167e7</code>）；"
    "站点三页一笔到 115,401 / 22,148 / 47,660（<code>PLACEHOLDER-site</code>）；"
    "四份描述型台账按现量收口到 421,498（<code>98bd29d</code> / <code>9c10b10</code>）；"
    "建档 4,574（<code>ccce016</code>）与对账页表末一行（<code>51d892d</code>）；"
    "常数每轮必换：<code>&lt;tr&gt;&lt;td&gt;</code> 从 217 处到 218 处。</li>"
)
N.insert(k + 1, CARD)
drop = [x for x, l in enumerate(N) if 'docs/rounds/round-327.md' in l and 'class="round"' in l]
assert len(drop) == 1, drop
del N[drop[0]]
cards = [x for x, l in enumerate(N) if l.startswith('<li><a class="round" href')]
assert len(cards) == 4, len(cards)
want = ["round-331", "round-330", "round-329", "round-328"]
got = [N[x].split("docs/rounds/")[1][:9] for x in cards]
assert got == want, got
out3 = "\n".join(N)
assert out3.count("round-331.md") == 2
assert out3.count("round-327.md") == 0, out3.count("round-327.md")
print("now", len(t.encode()), "->", len(out3.encode()), "card", len(CARD.encode()))

x = ROOT / "index.html"
u = x.read_text()
assert len(u.encode()) == 47021, len(u.encode())
P = u.split("\n")
assert P[126].startswith("    <b>Latest:</b> "), P[126][:40]
assert P[126].count("照上一轮的常数写断言会红。") == 1
PARA = (
    " Round 331 六笔、两仓：索引两页接上第 330 行、到 135,882 与 142,543（<code>40167e7</code>）；"
    "站点三页一笔到 115,401 / 22,148 / 47,660（<code>PLACEHOLDER-site</code>），map 补第 330 行、两段表后句一起推到 330 与 329，now 四卡换 330–327；"
    "四份描述型台账按现量口径分两支收口到 421,498（<code>98bd29d</code> / <code>9c10b10</code>），建档 4,574（<code>ccce016</code>），"
    "另在对账页表末补 R331 一行（<code>51d892d</code>）。"
    "另记：常数每轮必换，以 <code>&lt;tr&gt;&lt;td&gt;</code> 开头的行从 217 处涨到 218 处，核对单的真尾句也换了。"
)
P[126] = P[126] + PARA
assert P[128].count("round-330") == 2, P[128]
P[128] = P[128].replace("round-330", "round-331")
out4 = "\n".join(P)
assert out4.count("round-331") == 2
assert out4.count("round-330") == 0, out4.count("round-330")
print("index", len(u.encode()), "->", len(out4.encode()), "para", len(PARA.encode()))

if DRY:
    sys.exit(0)

m.write_text(out)
n.write_text(out3)
x.write_text(out4)
