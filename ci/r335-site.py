import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def sub(s, pairs):
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    return s


M = (ROOT / "map.html").read_text()
assert len(M.encode()) == 117367, len(M.encode())
ML = M.split("\n")
k = [i for i, l in enumerate(ML) if l.startswith("<tr><td>333</td>")]
assert len(k) == 1, k
assert ML[k[0] + 1].startswith("    </table>")
ML[k[0]] = sub(ML[k[0]], [
    ("台账句到一百八十四条、十三万八千二百一十八字节", "台账句到一百八十三条、十三万七千零五十字节"),
])
assert len(ML[k[0]].encode()) == 908, len(ML[k[0]].encode())
row = sub(ML[k[0]], [
    ("<tr><td>333</td>", "<tr><td>334</td>"),
    ("round-333.md", "round-334.md"),
    ("索引两页接上第 332 行、补记页到 137,050、主索引 143,676、份数句到二百九十八份；站点三页一笔到 116,384 / 22,175 / 48,364，Now 四卡换 332–329、台账句到一百八十三条、十三万七千零五十字节；四份描述型台账按逐页现量收口到十六页合计 424,857；建档 5,374；对账页表末补 R333 一行；两段表后句连着第十二轮一起推（332 与 331），差一轮的缺口照旧挂着",
     "索引两页接上第 333 行、补记页到 138,218、主索引 144,878、份数句到二百九十九份；站点三页一笔到 117,367 / 22,160 / 49,012，Now 四卡换 333–330、台账句到一百八十四条、十三万八千二百一十八字节；四份描述型台账按逐页现量收口到十六页合计 426,473；建档 3,986；对账页表末补 R334 一行；两段表后句连着第十三轮一起推（333 与 332），差一轮的缺口照旧挂着"),
])
ML.insert(k[0] + 1, row)
p1 = [i for i, l in enumerate(ML) if l.startswith('    <p style="margin-top:14px">表已排到第 333 行')]
assert len(p1) == 1, p1
ML[p1[0]] = sub(ML[p1[0]], [
    ("表已排到第 333 行", "表已排到第 334 行"),
    ("，落点与一句话都取自各轮自己的档案", "，第 334 行是 Round 335 补的，落点与一句话都取自各轮自己的档案"),
])
p2 = [i for i, l in enumerate(ML) if l.startswith('    <p style="margin-top:14px">表已排到第 332 行')]
assert len(p2) == 1, p2
ML[p2[0]] = sub(ML[p2[0]], [
    ("表已排到第 332 行", "表已排到第 333 行"),
    ("，落点与一句话都取自各轮自己的档案", "，第 333 行是 Round 334 补的，落点与一句话都取自各轮自己的档案"),
])
M2 = "\n".join(ML)
assert sum(1 for l in ML if l.startswith("<tr><td>")) == 222, sum(1 for l in ML if l.startswith("<tr><td>"))
assert M2.count("<tr><td>") == 346, M2.count("<tr><td>")
print("map", len(M.encode()), "->", len(M2.encode()), "row", len(row.encode()))


W = (ROOT / "now.html").read_text()
assert len(W.encode()) == 22160, len(W.encode())
WL = W.split("\n")
u = [i for i, l in enumerate(WL) if l.strip() == '<ul class="now">']
assert len(u) == 3, u
c = u[1]
assert WL[c + 1].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-333.md">')
CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-334.md"><b>Round 334</b>\u3000索引两页接上第 333 行、份数句到二百九十九份（<code>adb339e</code>）；站点三页一笔到 117,367 / 22,160 / 49,012（<code>94ffe3d</code>）；四份描述型台账按现量收口到 426,473（<code>78f1f17</code> / <code>f7f3e83</code>）；建档 3,986（<code>35a9439</code>）与对账页表末一行（<code>87ff9eb</code>）；三处断言常数靠小补丁救回来，六笔数据一笔没返工。'
WL.insert(c + 1, CARD)
d = [i for i, l in enumerate(WL) if l.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-330.md">')]
assert len(d) == 1, d
drop = WL[d[0]]
del WL[d[0]]
cards = [i for i, l in enumerate(WL) if l.startswith('<li><a class="round" href=')]
assert len(cards) == 4, len(cards)
names = [WL[i].split("rounds/")[1][:9] for i in cards]
assert names == ["round-334", "round-333", "round-332", "round-331"], names
t = [i for i, l in enumerate(WL) if l.startswith('      <li><b>台账</b><span>')]
assert len(t) == 1, t
WL[t[0]] = sub(WL[t[0]], [
    ("<code>round-333.md</code>", "<code>round-334.md</code>"),
    ("共二百九十八份", "共二百九十九份"),
    ("一百八十四条、十三万八千二百一十八字节，已排到第 333 行", "一百八十五条、十三万九千四百零一字节，已排到第 334 行"),
])
W2 = "\n".join(WL)
print("now", len(W.encode()), "->", len(W2.encode()), "card", len(CARD.encode()), "drop", len(drop.encode()))


SEG = (
    " Round 334 六笔、两仓：索引两页接上第 333 行、到 138,218 与 144,878（<code>adb339e</code>）；"
    "站点三页一笔到 117,367 / 22,160 / 49,012（<code>94ffe3d</code>），map 补第 333 行、两段表后句一起推到 333 与 332，now 四卡换 333–330；"
    "四份描述型台账按现量口径分两支收口到 426,473（<code>78f1f17</code> / <code>f7f3e83</code>），建档 3,986（<code>35a9439</code>），另在对账页表末补 R334 一行（<code>87ff9eb</code>）。"
    "另记：`<tr><td>` 的行首数与子串数是两把尺，一条断言里拿同一个 count 写两遍必自相矛盾；map 第 333 行台账句的份数与字节错了上一轮的一次，这一轮一并改回。"
)
I = (ROOT / "index.html").read_text()
assert len(I.encode()) == 49012, len(I.encode())
IL = I.split("\n")
r = [i for i, l in enumerate(IL) if l.startswith("    <b>Latest:</b> ")]
assert len(r) == 1, r
assert IL[r[0]].endswith("`now` 的字节账按三段拆，572 减 539 再减 6，落 22,175。")
IL[r[0]] = IL[r[0]] + SEG
assert IL[r[0] + 2].lstrip().startswith("分轮记录见第 333 轮 ")
IL[r[0] + 2] = sub(IL[r[0] + 2], [
    ("round-333.md", "round-334.md"),
    (">round-333<", ">round-334<"),
    ("第 333 轮", "第 334 轮"),
])
I2 = "\n".join(IL)
assert I2.count("round-334") == 2, I2.count("round-334")
assert I2.count("round-333") == 0, I2.count("round-333")
print("index", len(I.encode()), "->", len(I2.encode()), "seg", len(SEG.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

(ROOT / "map.html").write_text(M2)
(ROOT / "now.html").write_text(W2)
(ROOT / "index.html").write_text(I2)
