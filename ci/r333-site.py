import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------- map.html ----------
p1 = ROOT / "map.html"
s1 = p1.read_text()
assert len(s1.encode()) == 115401, len(s1.encode())
A = s1.split("\n")
i = [k for k, l in enumerate(A) if l.startswith("<tr><td>331</td>")]
assert len(i) == 1 and i[0] == 508, i
base = A[508]
assert A[509] == "    </table>"
assert len(base.encode()) == 911

NEW = base
pairs = [
    ("<tr><td>331</td>", "<tr><td>332</td>"),
    ("round-331.md", "round-332.md"),
    ("第 330 行", "第 331 行"),
    ("134,367", "135,882"),
    ("141,870", "142,543"),
    ("二百九十六份", "二百九十七份"),
    ("114,421 / 22,122 / 47,021", "115,401 / 22,148 / 47,660"),
    ("Now 四卡换 330–327", "Now 四卡换 331–328"),
    ("一百八十一条", "一百八十二条"),
    ("十三万四千三百六十七字节", "十三万五千八百八十二字节"),
    ("421,498", "423,143"),
    ("建档 4,574", "建档 5,098"),
    ("R331 一行", "R332 一行"),
    ("第十轮一起推（330 与 329）", "第十一轮一起推（331 与 330）"),
]
for o, n in pairs:
    assert NEW.count(o) == 1, (o, NEW.count(o))
    NEW = NEW.replace(o, n)
A.insert(509, NEW)

j = [k for k, l in enumerate(A) if l.startswith('    <p style="margin-top:14px">表已排到第 331 行')]
assert len(j) == 1, j
k1 = j[0]
assert k1 == 511, k1
assert A[k1].count("表已排到第") == 1
assert A[k1].count("落点与一句话都取自各轮自己的档案") == 1
A[k1] = A[k1].replace("表已排到第 331 行", "表已排到第 332 行")
A[k1] = A[k1].replace("落点与一句话都取自各轮自己的档案", "第 332 行是 Round 333 补的，落点与一句话都取自各轮自己的档案")

m = [k for k, l in enumerate(A) if l.startswith('    <p style="margin-top:14px">表已排到第 330 行')]
assert len(m) == 1, m
k2 = m[0]
assert k2 == 512, k2
assert A[k2].count("表已排到第") == 1
A[k2] = A[k2].replace("表已排到第 330 行", "表已排到第 331 行")
A[k2] = A[k2].replace("落点与一句话都取自各轮自己的档案", "第 331 行是 Round 332 补的，落点与一句话都取自各轮自己的档案")

o1 = "\n".join(A)
assert sum(1 for l in A if l.startswith("<tr><td>")) == 220
assert o1.count("<tr><td>") == 344
assert o1.count("<table") == 4 and o1.count("</table>") == 4
assert o1.count("表已排到第 332 行") == 1
assert o1.count("表已排到第 331 行") == 1
assert o1.endswith("\n")
assert o1.startswith(s1[:300])

# ---------- now.html ----------
p2 = ROOT / "now.html"
s2 = p2.read_text()
assert len(s2.encode()) == 22148, len(s2.encode())
assert s2.count("round-332.md") == 0
B = s2.split("\n")
u = [k for k, l in enumerate(B) if l.strip() == '<ul class="now">']
assert u == [91, 105, 186], u
assert B[105].strip() == '<ul class="now">'

CARD = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-332.md">'
    '<b>Round 332</b>　索引两页接上第 331 行、份数句到二百九十七份（<code>40167e7</code>）；'
    '站点三页一笔到 115,401 / 22,148 / 47,660（<code>7a3814c</code>）；'
    '四份描述型台账按现量收口到 423,143（<code>64aef11</code> / <code>9aa2d3b</code>）；'
    '建档 5,098（<code>136febe</code>）与对账页表末一行（<code>a58f2fd</code>）；'
    '卡与 Latest 天然滞后一轮：写的号得先在 <code>git log</code> 里存在。</li>'
)
assert B[106].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-331.md">')
B.insert(106, CARD)

d = [k for k, l in enumerate(B) if 'rounds/round-328.md"' in l and l.startswith('<li><a class="round"')]
assert len(d) == 1, d
del B[d[0]]

cards = [l for l in B if l.startswith('<li><a class="round"')]
assert len(cards) == 4, len(cards)
order = [c.split("rounds/")[1][:9] for c in cards]
assert order == ["round-332", "round-331", "round-330", "round-329"], order
assert "\n".join(B).count("round-328.md") == 0

t = [k for k, l in enumerate(B) if l.startswith("      <li><b>台账</b><span>")]
assert len(t) == 1, t
k3 = t[0]
assert k3 == 95, k3
line = B[k3]
for o, n in [
    ("<code>round-331.md</code>", "<code>round-332.md</code>"),
    ("共二百九十六份", "共二百九十七份"),
    ("一百八十二条、十三万五千八百八十二字节，已排到第 331 行", "一百八十三条、十三万七千零五十字节，已排到第 332 行"),
]:
    assert line.count(o) == 1, (o, line.count(o))
    line = line.replace(o, n)
B[k3] = line
o2 = "\n".join(B)
assert o2.count("round-332.md") == 2
assert o2.count("round-331.md") == 1
assert o2.endswith("\n")

# ---------- index.html ----------
p3 = ROOT / "index.html"
s3 = p3.read_text()
assert len(s3.encode()) == 47660, len(s3.encode())
C = s3.split("\n")
assert C[126].startswith("    <b>Latest:</b> ")
assert C[126].endswith("核对单的真尾句也换了。")
assert s3.count("round-332") == 0
assert s3.count("round-331") == 2

SEG = (
    " Round 332 六笔、两仓：索引两页接上第 331 行、到 135,882 与 142,543（<code>40167e7</code>）；"
    "站点三页一笔到 115,401 / 22,148 / 47,660（<code>7a3814c</code>），map 补第 331 行、两段表后句一起推到 331 与 330，now 四卡换 331–328；"
    "四份描述型台账按现量口径分两支收口到 423,143（<code>64aef11</code> / <code>9aa2d3b</code>），建档 5,098（<code>136febe</code>），"
    "另在对账页表末补 R332 一行（<code>a58f2fd</code>）。另记：卡与 Latest 天然滞后一轮、写的是上一轮的六笔，号得先在 <code>git log</code> 里存在；"
    "头版误填一处占位符，只能追一笔修正载荷（<code>4a8a23f</code>）。"
)
C[126] = C[126] + SEG

assert C[128] == '    分轮记录见第 330 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-331.md">round-331</a>。', repr(C[128])
C[128] = '    分轮记录见第 332 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-332.md">round-332</a>。'
o3 = "\n".join(C)
assert o3.count("round-332") == 2
assert o3.count("round-331") == 0
assert o3.endswith("\n")

print("map", len(s1.encode()), "->", len(o1.encode()), "row", len(NEW.encode()))
print("now", len(s2.encode()), "->", len(o2.encode()), "card", len(CARD.encode()))
print("index", len(s3.encode()), "->", len(o3.encode()), "seg", len(SEG.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p1.write_text(o1)
p2.write_text(o2)
p3.write_text(o3)
