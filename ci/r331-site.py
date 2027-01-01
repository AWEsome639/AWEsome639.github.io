import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------- map.html ----------------
p = ROOT / "map.html"
s = p.read_text()
assert len(s.encode()) == 113378, len(s.encode())
L = s.split("\n")
assert sum(1 for l in L if l.startswith("<tr><td>")) == 217

hits = [k for k, l in enumerate(L) if l.startswith("<tr><td>329</td>")]
assert len(hits) == 1, hits
i = hits[0]
assert L[i + 1] == "    </table>", repr(L[i + 1])
T = L[i]
assert T.count("round-329.md") == 1

NROW = T
for a, b in [
    ("<tr><td>329</td>", "<tr><td>330</td>"),
    ("round-329.md", "round-330.md"),
    ("第 328 行、补记页到 131,395、主索引 139,681、份数句到二百九十四份",
     "第 329 行、补记页到 132,917、主索引 140,835、份数句到二百九十五份"),
    ("112,332 / 21,983 / 45,660", "113,378 / 22,058 / 46,375"),
    ("四卡换 328–325", "四卡换 329–326"),
    ("一百七十九条", "一百八十条"),
    ("十三万一千三百九十五字节", "十三万二千九百一十七字节"),
    ("合计 417,909", "合计 419,745"),
    ("建档 4,076", "建档 4,558"),
    ("补 R329 一行", "补 R330 一行"),
    ("（328 与 327）", "（329 与 328）"),
]:
    assert NROW.count(a) == 1, (a, NROW.count(a))
    NROW = NROW.replace(a, b)
assert NROW.count("417,909") == 0 and NROW.count("419,745") == 1
L.insert(i + 1, NROW)

h1 = [k for k, l in enumerate(L) if l.lstrip().startswith('<p style="margin-top:14px">') and "表已排到第 329 行" in l]
assert len(h1) == 1, h1
j1 = h1[0]
assert L[j1].count("第 330 行是 Round 331 补的，") == 0
assert L[j1].count("落点与一句话都取自各轮自己的档案") == 1
L[j1] = L[j1].replace("表已排到第 329 行", "表已排到第 330 行")
L[j1] = L[j1].replace("落点与一句话都取自各轮自己的档案", "第 330 行是 Round 331 补的，落点与一句话都取自各轮自己的档案")

h2 = [k for k, l in enumerate(L) if l.lstrip().startswith('<p style="margin-top:14px">') and "表已排到第 328 行" in l]
assert len(h2) == 1, h2
j2 = h2[0]
assert L[j2].count("第 329 行是 Round 330 补的，") == 0
L[j2] = L[j2].replace("表已排到第 328 行", "表已排到第 329 行")
L[j2] = L[j2].replace("落点与一句话都取自各轮自己的档案", "第 329 行是 Round 330 补的，落点与一句话都取自各轮自己的档案")

out = "\n".join(L)
assert out.count("<tr><td>330</td>") == 1
assert out.count("表已排到第 330 行") == 1 and out.count("表已排到第 329 行") == 1
assert out.endswith("\n")
assert sum(1 for l in out.split("\n") if l.startswith("<tr><td>")) == 218

# ---------------- now.html ----------------
q = ROOT / "now.html"
n = q.read_text()
assert len(n.encode()) == 22058, len(n.encode())
N = n.split("\n")
assert N[95].lstrip().startswith("<li><b>台账</b><span>")
assert N[95].count("round-329.md") == 1
assert N[95].count("二百九十四份") == 1
assert N[95].count("一百八十条") == 1
assert N[95].count("十三万二千九百一十七字节") == 1
assert N[95].count("第 329 行") == 1
N[95] = (N[95]
         .replace("round-329.md", "round-330.md")
         .replace("二百九十四份", "二百九十五份")
         .replace("一百八十条", "一百八十一条")
         .replace("十三万二千九百一十七字节", "十三万四千三百六十七字节")
         .replace("第 329 行", "第 330 行"))
assert N[95].count("round-330.md") == 1

uls = [k for k, l in enumerate(N) if l.strip() == '<ul class="now">']
assert len(uls) == 3, uls
u = [k for k in uls if 'class="round" href' in N[k + 1]]
assert len(u) == 1, u
u = u[0]
idx = [k for k in range(u + 1, u + 8) if 'class="round" href' in N[k]]
assert len(idx) >= 4
first = idx[0]
CARD = N[first]
assert "round-329.md" in CARD
NCARD = CARD
for a, b in [
    ("round-329.md", "round-330.md"),
    ("<b>Round 329</b>", "<b>Round 330</b>"),
    ("第 328 行、份数句到二百九十四份（<code>166d6bd</code>）", "第 329 行、份数句到二百九十五份（<code>d0c64d4</code>）"),
    ("112,332 / 21,983 / 45,660（<code>a9d1db1</code>）", "113,378 / 22,058 / 46,375（<code>e41cd78</code>）"),
    ("417,909（<code>576bfad</code> / <code>f639c11</code>）", "419,745（<code>1298ab0</code> / <code>c60584e</code>）"),
    ("建档 4,076（<code>f47838b</code>）", "建档 4,558（<code>3acdd62</code>）"),
    ("（<code>52c5088</code>）", "（<code>336597f</code>）"),
    ("断言里的常数先现量：以 <code>&lt;tr&gt;&lt;td&gt;</code> 开头的行全页 216 处。",
     "同名未必同数：map 里旧档案名只一处、首页末行倒有两处，常数得逐页现量。"),
]:
    assert NCARD.count(a) == 1, (a, NCARD.count(a))
    NCARD = NCARD.replace(a, b)
assert NCARD.count("Round 330") == 1
N.insert(first, NCARD)

old = [k for k, l in enumerate(N) if 'class="round" href' in l and "round-326.md" in l]
assert len(old) == 1, old
del N[old[0]]
seq = []
for k in range(u + 1, u + 8):
    if 'class="round" href' in N[k]:
        seq.append(N[k].split("rounds/")[1][:9])
assert len(seq) == 4, seq
assert seq == ["round-330", "round-329", "round-328", "round-327"], seq

out2 = "\n".join(N)
assert out2.count("round-330.md") == 2
assert out2.count("round-326.md") == 0
assert out2.endswith("\n")

# ---------------- index.html ----------------
r = ROOT / "index.html"
h = r.read_text()
assert len(h.encode()) == 46375, len(h.encode())
H = h.split("\n")
assert H[126].startswith("    <b>Latest:</b> ")
assert H[126].endswith("上一轮那个 1 是旧名归零的数。"), H[126][-26:]
SEG = (' Round 330 六笔、两仓：索引两页接上第 329 行、到 132,917 与 140,835（<code>d0c64d4</code>）；'
       '站点三页一笔到 113,378 / 22,058 / 46,375（<code>e41cd78</code>），map 补第 329 行、两段表后句一起推到 329 与 328，now 四卡换 329–326；'
       '四份描述型台账按现量口径分两支收口到 419,745（<code>1298ab0</code> / <code>c60584e</code>），建档 4,558（<code>3acdd62</code>），'
       '另在对账页表末补 R330 一行（<code>336597f</code>）。另记：同名未必同数，map 里 <code>round-328.md</code> 只一处、首页末行旧名倒有两处，照上一轮的常数写断言会红。')
H[126] = H[126] + SEG
assert H[128].startswith("    分轮记录见第 329 轮 ")
assert H[128].count("round-329") == 2
H[128] = H[128].replace("第 329 轮", "第 330 轮").replace("round-329.md", "round-330.md").replace(">round-329<", ">round-330<")
assert H[128].count("round-330") == 2, H[128]
out3 = "\n".join(H)
assert out3.count("round-329") == 0
assert out3.count("round-330") == 2
assert out3.endswith("\n")

d1 = len(out.encode()) - len(s.encode())
d2 = len(out2.encode()) - len(n.encode())
d3 = len(out3.encode()) - len(h.encode())
print("map", len(s.encode()), "->", len(out.encode()), "d", d1, "row", len(NROW.encode()))
print("now", len(n.encode()), "->", len(out2.encode()), "d", d2, "card", len(NCARD.encode()))
print("index", len(h.encode()), "->", len(out3.encode()), "d", d3, "seg", len(SEG.encode()))
print("three", 181811 + d1 + d2 + d3, "16pages", 419745 + d1 + d2 + d3)

if os.environ.get("DRY"):
    sys.exit(0)

p.write_text(out)
q.write_text(out2)
r.write_text(out3)
