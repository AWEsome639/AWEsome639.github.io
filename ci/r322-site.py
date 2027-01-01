import os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

ROW = "<tr><td>321</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-321.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 320 行、补记页到 120,107、主索引 129,354、份数句到二百八十六份；站点三页一笔到 104,685 / 21,795 / 40,434，Now 四卡换 317–320、台账句到一百七十一条、十二万零一百零七字节；四份描述型台账分两支收口到十六页合计 404,914；建档 2,852；两段表后句连着第二轮一起推（320 与 319），差一轮的缺口照旧挂着</td></tr>"

CARD = "<li><a class=\"round\" href=\"https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-321.md\"><b>Round 321</b>\u3000索引两页接上第 320 行、份数句到二百八十六份（<code>a0f66ca</code>）；站点三页一笔到 104,685 / 21,795 / 40,434（<code>86d0593</code>）；四份描述型台账分两支收口到 404,914（<code>b173e7c</code> / <code>e539a0a</code>）；建档 2,852（<code>b6736ff</code>）；map 表后两段说明连着第二轮一起推。</li>"

LATEST = " Round 321 六笔数据，两仓次序照旧：索引两页到 120,107 / 129,354（<code>a0f66ca</code>）；站点三页一笔到 104,685 / 21,795 / 40,434（<code>86d0593</code>），map 补上第 320 行、两段表后句一起推到 320 与 319；四份描述型台账分两支收口到 404,914（<code>b173e7c</code> / <code>e539a0a</code>），建档 2,852（<code>b6736ff</code>）。另记：两段几乎一样的说明，只同步推进、不肯收口，差一轮的缺口就一直挂着，看着倒像已经补上了。"

m = ROOT / "map.html"
s = m.read_text(encoding="utf-8")
L = s.split("\n")
i = [k for k, l in enumerate(L) if l.startswith("<tr><td>320</td>")]
assert len(i) == 1, i
i = i[0]
assert L[i + 1] == "    </table>", repr(L[i + 1])
L.insert(i + 1, ROW)
p1 = [k for k, l in enumerate(L) if l.lstrip().startswith('<p style="margin-top:14px">表已排到第 320 行')]
assert len(p1) == 1, p1
p1 = p1[0]
a1 = "第 320 行是 Round 321 补的，落点与"
assert L[p1].count(a1) == 1
L[p1] = L[p1].replace("表已排到第 320 行", "表已排到第 321 行", 1)
L[p1] = L[p1].replace(a1, "第 320 行是 Round 321 补的，第 321 行是 Round 322 补的，落点与")
p2 = [k for k, l in enumerate(L) if l.lstrip().startswith('<p style="margin-top:14px">表已排到第 319 行')]
assert len(p2) == 1, p2
p2 = p2[0]
a2 = "第 319 行是 Round 320 补的，落点与"
assert L[p2].count(a2) == 1
L[p2] = L[p2].replace("表已排到第 319 行", "表已排到第 320 行", 1)
L[p2] = L[p2].replace(a2, "第 319 行是 Round 320 补的，第 320 行是 Round 321 补的，落点与")
ms = "\n".join(L)
assert ms.count("<tr><td>321</td>") == 1

n = ROOT / "now.html"
t = n.read_text(encoding="utf-8")
TL = t.split("\n")
led = [k for k, l in enumerate(TL) if l.lstrip().startswith("<li><b>台账</b><span>")]
assert len(led) == 1, led
led = led[0]
assert TL[led].count("round-320.md") == 1
assert TL[led].count("（R36 起共二百八十五份）") == 1
ol = "一百七十一条、十二万零一百零七字节，已排到第 320 行"
assert TL[led].count(ol) == 1
TL[led] = TL[led].replace("round-320.md", "round-321.md")
TL[led] = TL[led].replace("（R36 起共二百八十五份）", "（R36 起共二百八十六份）")
TL[led] = TL[led].replace(ol, "一百七十二条、十二万一千四百零二字节，已排到第 321 行")
t = "\n".join(TL)
NL = t.split("\n")
cards = [k for k, l in enumerate(NL) if 'class="round" href' in l]
assert len(cards) == 4, cards
NL.insert(cards[0], CARD)
gone = [k for k, l in enumerate(NL) if 'docs/rounds/round-317.md' in l]
assert len(gone) == 1, gone
del NL[gone[0]]
t = "\n".join(NL)
assert t.count('class="round" href') == 4

x = ROOT / "index.html"
u = x.read_text(encoding="utf-8")
SL = u.split("\n")
e = [k for k, l in enumerate(SL) if l.lstrip().startswith("<b>Latest:</b> ")]
assert len(e) == 1, e
e = e[0]
tail = "就没人回头看中间。"
assert SL[e].endswith(tail), repr(SL[e][-40:])
SL[e] = SL[e] + LATEST
f = [k for k, l in enumerate(SL) if "分轮记录见第 320 轮" in l]
assert len(f) == 1, f
f = f[0]
assert SL[f].count("round-320") == 2
SL[f] = SL[f].replace("第 320 轮", "第 321 轮").replace("round-320", "round-321")
us = "\n".join(SL)
assert us.count("第 321 轮") == 1

if os.environ.get("DRY"):
    print(len(ms.encode()), len(t.encode()), len(us.encode()))
    sys.exit(0)
m.write_text(ms, encoding="utf-8")
n.write_text(t, encoding="utf-8")
x.write_text(us, encoding="utf-8")
print(len(ms.encode()), len(t.encode()), len(us.encode()))
