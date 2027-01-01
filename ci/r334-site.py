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
assert len(M.encode()) == 116384, len(M.encode())
ML = M.split("\n")
k = [i for i, l in enumerate(ML) if l.startswith("<tr><td>332</td>")]
assert len(k) == 1, k
assert ML[k[0] + 1].startswith("    </table>")
row = sub(ML[k[0]], [
    ("<tr><td>332</td>", "<tr><td>333</td>"),
    ("round-332.md", "round-333.md"),
    ("索引两页接上第 331 行、补记页到 135,882、主索引 142,543、份数句到二百九十七份；站点三页一笔到 115,401 / 22,148 / 47,660，Now 四卡换 331–328、台账句到一百八十二条、十三万五千八百八十二字节；四份描述型台账按逐页现量收口到十六页合计 423,143；建档 5,098；对账页表末补 R332 一行；两段表后句连着第十一轮一起推（331 与 330），差一轮的缺口照旧挂着",
     "索引两页接上第 332 行、补记页到 137,050、主索引 143,676、份数句到二百九十八份；站点三页一笔到 116,384 / 22,175 / 48,364，Now 四卡换 332–329、台账句到一百八十四条、十三万八千二百一十八字节；四份描述型台账按逐页现量收口到十六页合计 424,857；建档 5,374；对账页表末补 R333 一行；两段表后句连着第十二轮一起推（332 与 331），差一轮的缺口照旧挂着"),
])
ML.insert(k[0] + 1, row)
p1 = [i for i, l in enumerate(ML) if l.startswith('    <p style="margin-top:14px">表已排到第 332 行')]
assert len(p1) == 1, p1
ML[p1[0]] = sub(ML[p1[0]], [
    ("表已排到第 332 行", "表已排到第 333 行"),
    ("，落点与一句话都取自各轮自己的档案", "，第 333 行是 Round 334 补的，落点与一句话都取自各轮自己的档案"),
])
p2 = [i for i, l in enumerate(ML) if l.startswith('    <p style="margin-top:14px">表已排到第 331 行')]
assert len(p2) == 1, p2
ML[p2[0]] = sub(ML[p2[0]], [
    ("表已排到第 331 行", "表已排到第 332 行"),
    ("，落点与一句话都取自各轮自己的档案", "，第 332 行是 Round 333 补的，落点与一句话都取自各轮自己的档案"),
])
M2 = "\n".join(ML)
assert sum(1 for l in ML if l.startswith("<tr><td>")) == 221
assert M2.count("<tr><td>") == 345
print("map", len(M.encode()), "->", len(M2.encode()), "row", len(row.encode()))


W = (ROOT / "now.html").read_text()
assert len(W.encode()) == 22175, len(W.encode())
WL = W.split("\n")
u = [i for i, l in enumerate(WL) if l.strip() == '<ul class="now">']
assert len(u) == 3, u
c = u[1]
assert WL[c + 1].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-332.md">')
CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-333.md"><b>Round 333</b>\u3000索引两页接上第 332 行、份数句到二百九十八份（<code>c35aa70</code>）；站点三页一笔到 116,384 / 22,175 / 48,364（<code>cf29b36</code>）；四份描述型台账按现量收口到 424,857（<code>6fca24e</code> / <code>17e846d</code>）；建档 5,374（<code>25035e5</code>）与对账页表末一行（<code>bc37758</code>）；档案尾句只当线索、名字出现几次要现量，字节账按三段拆。'
WL.insert(c + 1, CARD)
d = [i for i, l in enumerate(WL) if l.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-329.md">')]
assert len(d) == 1, d
old329 = WL[d[0]]
del WL[d[0]]
cards = [i for i, l in enumerate(WL) if l.startswith('<li><a class="round" href=')]
assert len(cards) == 4, len(cards)
names = [WL[i].split("rounds/")[1][:9] for i in cards]
assert names == ["round-333", "round-332", "round-331", "round-330"], names
t = [i for i, l in enumerate(WL) if l.startswith('      <li><b>台账</b><span>')]
assert len(t) == 1, t
WL[t[0]] = sub(WL[t[0]], [
    ("<code>round-332.md</code>", "<code>round-333.md</code>"),
    ("共二百九十七份", "共二百九十八份"),
    ("一百八十三条、十三万七千零五十字节，已排到第 332 行", "一百八十四条、十三万八千二百一十八字节，已排到第 333 行"),
])
W2 = "\n".join(WL)
print("now", len(W.encode()), "->", len(W2.encode()), "card", len(CARD.encode()), "drop", len(old329.encode()))


SEG = (
    " Round 333 六笔、两仓：索引两页接上第 332 行、到 137,050 与 143,676（<code>c35aa70</code>）；"
    "站点三页一笔到 116,384 / 22,175 / 48,364（<code>cf29b36</code>），map 补第 332 行、两段表后句一起推到 332 与 331，now 四卡换 332–329；"
    "四份描述型台账按现量口径分两支收口到 424,857（<code>6fca24e</code> / <code>17e846d</code>），建档 5,374（<code>25035e5</code>），另在对账页表末补 R333 一行（<code>bc37758</code>）。"
    "另记：上一轮档案里的尾句只当线索、名字出现几次要现量；`now` 的字节账按三段拆，572 减 539 再减 6，落 22,175。"
)
I = (ROOT / "index.html").read_text()
assert len(I.encode()) == 48364, len(I.encode())
IL = I.split("\n")
r = [i for i, l in enumerate(IL) if l.startswith("    <b>Latest:</b> ")]
assert len(r) == 1, r
assert IL[r[0]].endswith("（<code>4a8a23f</code>）。")
IL[r[0]] = IL[r[0]] + SEG
assert IL[r[0] + 2].lstrip().startswith("分轮记录见第 332 轮 ")
IL[r[0] + 2] = sub(IL[r[0] + 2], [
    ("round-332.md", "round-333.md"),
    (">round-332<", ">round-333<"),
    ("第 332 轮", "第 333 轮"),
])
I2 = "\n".join(IL)
assert I2.count("round-333") == 2, I2.count("round-333")
assert I2.count("round-332") == 0
print("index", len(I.encode()), "->", len(I2.encode()), "seg", len(SEG.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

(ROOT / "map.html").write_text(M2)
(ROOT / "now.html").write_text(W2)
(ROOT / "index.html").write_text(I2)
