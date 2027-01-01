import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

NEWROW = '<tr><td>328</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-328.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 327 行、补记页到 129,878、主索引 138,366、份数句到二百九十三份；站点三页一笔到 111,286 / 21,918 / 44,910，Now 四卡换 327–324、台账句到一百七十八条、十二万九千八百七十八字节；四份描述型台账按逐页现量收口到十六页合计 416,048，合计自此只由现量相加，上一轮那个数只当参照；建档 4,152；对账页表末补 R328 一行；两段表后句连着第九轮一起推（327 与 326），差一轮的缺口照旧挂着</td></tr>'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-328.md"><b>Round 328</b>　索引两页接上第 327 行、份数句到二百九十三份（<code>04cc716</code>）；站点三页一笔到 111,286 / 21,918 / 44,910（<code>eda4410</code>）；四份描述型台账按现量收口到 416,048（<code>d17500c</code> / <code>0c6a4ba</code>）；建档 4,152（<code>e08e72b</code>）与对账页表末一行（<code>91fb592</code>）；同样式的段有三处，按样式取会多一处。</li>'

LATEST = ' Round 328 六笔、两仓：索引两页接上第 327 行、到 129,878 与 138,366（<code>04cc716</code>）；站点三页一笔到 111,286 / 21,918 / 44,910（<code>eda4410</code>），map 补第 327 行、两段表后句一起推到 327 与 326，now 四卡换 327–324；四份描述型台账按现量口径分两支收口到 416,048（<code>d17500c</code> / <code>0c6a4ba</code>），建档 4,152（<code>e08e72b</code>，另推一笔订正开头笔数 <code>851941</code>），另在对账页表末补 R328 一行（<code>91fb592</code>）。另记：map 里带 <code>&lt;p style="margin-top:14px"&gt;</code> 的段有三处、不止表后那两段，按样式取会取到三处；推上去的 content 行首多一个空行会多一字节。'

# ---- map.html
p1 = ROOT / "map.html"
s1 = p1.read_text()
assert len(s1.encode()) == 111286, len(s1.encode())
assert s1.count("<table") == 4
assert s1.count("</table>") == 4
L = s1.split("\n")
r = [i for i, l in enumerate(L) if l.startswith("<tr><td>327</td>")]
assert len(r) == 1, r
i = r[0]
assert L[i + 1] == "    </table>"
L.insert(i + 1, NEWROW)
assert L[i + 2] == "    </table>"
rows = [l for l in L if l.startswith("<tr><td>")]
assert len(rows) == 216, len(rows)
assert L[i - 1].startswith("<tr><td>326</td>")
p1t = [i for i, l in enumerate(L) if l.startswith('    <p style="margin-top:14px">表已排到第 327 行')]
assert len(p1t) == 1, p1t
a = p1t[0]
L[a] = L[a].replace("表已排到第 327 行", "表已排到第 328 行", 1)
anchor = "落点与一句话都取自各轮自己的档案"
assert L[a].count(anchor) == 1
L[a] = L[a].replace(anchor, "第 328 行是 Round 329 补的，" + anchor, 1)
p2t = [i for i, l in enumerate(L) if l.startswith('    <p style="margin-top:14px">表已排到第 326 行')]
assert len(p2t) == 1, p2t
b = p2t[0]
L[b] = L[b].replace("表已排到第 326 行", "表已排到第 327 行", 1)
assert L[b].count(anchor) == 1
L[b] = L[b].replace(anchor, "第 327 行是 Round 328 补的，" + anchor, 1)
out1 = "\n".join(L)
assert out1.count("<table") == 4 and out1.count("</table>") == 4
assert out1.count("<tr><td>328</td>") == 1
assert out1.count("第 329 补的") == 0
assert out1.count("第 328 行是 Round 329 补的，") == 1
assert out1.count("第 327 行是 Round 328 补的，") == 2
assert out1.count("表已排到第 328 行") == 1
assert out1.count("表已排到第 327 行") == 1

# ---- now.html
p2 = ROOT / "now.html"
s2 = p2.read_text()
assert len(s2.encode()) == 21918, len(s2.encode())
N = s2.split("\n")
assert N[95].startswith("      <li><b>台账</b><span>")
led = N[95]
for a_old, a_new in [
    ("round-327.md", "round-328.md"),
    ("共二百九十二份", "共二百九十三份"),
    ("一百七十八条", "一百七十九条"),
    ("十二万九千八百七十八字节", "十三万一千三百九十五字节"),
    ("已排到第 327 行", "已排到第 328 行"),
]:
    assert led.count(a_old) == 1, a_old
    led = led.replace(a_old, a_new, 1)
N[95] = led
c = [i for i, l in enumerate(N) if l.startswith('<li><a class="round" href=') and "round-327.md" in l]
assert len(c) == 1, c
N.insert(c[0], CARD)
d = [i for i, l in enumerate(N) if l.startswith('<li><a class="round" href=') and "round-324.md" in l]
assert len(d) == 1, d
del N[d[0]]
cards = [l for l in N if l.startswith('<li><a class="round" href=')]
assert len(cards) == 4, len(cards)
order = [x.split("rounds/")[1][:9] for x in cards]
assert order == ["round-328", "round-327", "round-326", "round-325"], order
out2 = "\n".join(N)
assert out2.count("round-324.md") == 0
assert out2.count("一百七十九条") == 1

# ---- index.html
p3 = ROOT / "index.html"
s3 = p3.read_text()
assert len(s3.encode()) == 44910, len(s3.encode())
I = s3.split("\n")
assert I[126].startswith("    <b>Latest:</b> ")
assert I[126].endswith("得先 <code>lstrip()</code>。")
I[126] = I[126] + LATEST
assert I[128].startswith("    分轮记录见第 327 轮 ")
assert "round-327" in I[128]
I[128] = '    分轮记录见第 328 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-328.md">round-328</a>。'
out3 = "\n".join(I)
assert out3.count("round-328") == 2
assert out3.count("round-327") == 0

print("map", len(s1.encode()), "->", len(out1.encode()), "delta", len(out1.encode()) - len(s1.encode()))
print("now", len(s2.encode()), "->", len(out2.encode()), "delta", len(out2.encode()) - len(s2.encode()))
print("index", len(s3.encode()), "->", len(out3.encode()), "delta", len(out3.encode()) - len(s3.encode()))
print("sum", len(out1.encode()) + len(out2.encode()) + len(out3.encode()))
print("row", len(NEWROW.encode()), "card", len(CARD.encode()), "latest", len(LATEST.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p1.write_text(out1)
p2.write_text(out2)
p3.write_text(out3)
