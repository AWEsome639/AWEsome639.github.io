import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MP = ROOT / "map.html"
NP = ROOT / "now.html"
IP = ROOT / "index.html"

BASEP = '    <p style="margin-top:14px">'
ROW = "<tr><td>324</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-324.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 323 行、补记页到 124,122、主索引 133,333、份数句到二百八十九份；站点三页一笔到 107,376 / 21,796 / 42,325，Now 四卡换 323–320、台账句到一百七十四条、十二万四千一百二十二字节；四份描述型台账分两支收口到十六页合计 409,497；建档 3,106；两段表后句连着第五轮一起推（324 与 323），差一轮的缺口照旧挂着</td></tr>"

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-324.md"><b>Round 324</b>\u3000索引两页接上第 323 行、份数句到二百八十九份（<code>4d824f7</code>）；站点三页一笔到 107,376 / 21,796 / 42,325（<code>d8d94f0</code>）；四份描述型台账分两支收口到 409,497（<code>c168964</code> / <code>2a2a548</code>）；建档 3,106（<code>d6eb80f</code>）；长稿抄进参数时少了三个字。</li>'

PARA = " Round 324 五笔数据，次序照旧：索引两页到 124,122 / 133,333（<code>4d824f7</code>）；站点三页一笔到 107,376 / 21,796 / 42,325（<code>d8d94f0</code>），map 补上第 323 行、两段表后句一起推到 323 与 322，now 四卡换 323–320 而净短五字节；四份描述型台账分两支收口到 409,497（<code>c168964</code> / <code>2a2a548</code>），建档 3,106（<code>d6eb80f</code>）。另记：这一轮的坑不在库里，在手抄那一步——站点载荷本机 6,241 字节，抄进调用参数只剩 6,232，「上下文」三字丢了，落地比干跑少九字节；另有一处断言拿字数当字节，122,777 被量成 77,025。长稿的落地字节与干跑字节，要对同一张单子。"

# ---------- map.html ----------
s = MP.read_text(encoding="utf-8")
assert len(s.encode()) == 107376, len(s.encode())
assert s.count("<table") == 4 and s.count("</table>") == 4
L = s.split("\n")
assert L[500].startswith("<tr><td>323</td>"), L[500][:30]
assert L[501] == "    </table>", repr(L[501])
assert L[502].startswith(BASEP + "表已排到第 323 行"), L[502][:60]
assert L[503].startswith(BASEP + "表已排到第 322 行"), L[503][:60]

L.insert(501, ROW)
assert L[501].startswith("<tr><td>324</td>")
assert L[502] == "    </table>"
p1 = L[503]
assert p1.count("表已排到第 323 行") == 1
assert p1.count("第 323 行是 Round 324 补的，落点与一句话都取自") == 1
p1 = p1.replace("表已排到第 323 行", "表已排到第 324 行", 1)
p1 = p1.replace("第 323 行是 Round 324 补的，落点与一句话都取自",
                "第 323 行是 Round 324 补的，第 324 行是 Round 325 补的，落点与一句话都取自", 1)
L[503] = p1
p2 = L[504]
assert p2.count("表已排到第 322 行") == 1
assert p2.count("第 322 行是 Round 323 补的，落点与一句话都取自") == 1
p2 = p2.replace("表已排到第 322 行", "表已排到第 323 行", 1)
p2 = p2.replace("第 322 行是 Round 323 补的，落点与一句话都取自",
                "第 322 行是 Round 323 补的，第 323 行是 Round 324 补的，落点与一句话都取自", 1)
L[504] = p2
outm = "\n".join(L)
assert outm.count("<table") == 4 and outm.count("</table>") == 4

# ---------- now.html ----------
n = NP.read_text(encoding="utf-8")
assert len(n.encode()) == 21796, len(n.encode())
N = n.split("\n")
t = [i for i, x in enumerate(N) if x.strip().startswith("<li><b>台账</b>")]
assert len(t) == 1, t
ti = t[0]
assert len(N[ti].encode()) == 409, len(N[ti].encode())
line = N[ti]
for old, new in [("round-323.md", "round-324.md"),
                 ("二百八十八份", "二百八十九份"),
                 ("一百七十四条", "一百七十五条"),
                 ("十二万四千一百二十二字节", "十二万五千四百五十七字节"),
                 ("第 323 行", "第 324 行")]:
    assert line.count(old) == 1, (old, line.count(old))
    line = line.replace(old, new, 1)
assert "round-324.md" in line and "二百八十九份" in line
N[ti] = line

u = [i for i, x in enumerate(N) if x.strip() == '<ul class="now">']
assert len(u) == 3, u
ui = [i for i in u if N[i + 1].strip().startswith('<li><a class="round" href')]
assert len(ui) == 1, ui
ui = ui[0]
cards = []
for k in range(ui + 1, ui + 8):
    if N[k].strip() == "</ul>":
        break
    cards.append(k)
assert len(cards) == 4, cards
seq = [N[k].split("rounds/")[1][:9] for k in cards]
assert seq == ["round-323", "round-322", "round-321", "round-320"], seq
N.insert(cards[0], CARD)
new_cards = []
for k in range(ui + 1, ui + 8):
    if N[k].strip() == "</ul>":
        break
    new_cards.append(k)
assert len(new_cards) == 5, new_cards
seq2 = [N[k].split("rounds/")[1][:9] for k in new_cards]
assert seq2[0] == "round-324", seq2
old320 = "https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-320.md"
hit = [k for k in new_cards if old320 in N[k]]
assert len(hit) == 1, hit
del N[hit[0]]
final = []
for k in range(ui + 1, ui + 8):
    if N[k].strip() == "</ul>":
        break
    final.append(k)
assert len(final) == 4, final
seq3 = [N[k].split("rounds/")[1][:9] for k in final]
assert seq3 == ["round-324", "round-323", "round-322", "round-321"], seq3
outn = "\n".join(N)

# ---------- index.html ----------
m = IP.read_text(encoding="utf-8")
assert len(m.encode()) == 42325, len(m.encode())
M = m.split("\n")
li = [i for i, x in enumerate(M) if x.startswith("    <b>Latest:</b> ")]
assert len(li) == 1, li
li = li[0]
assert M[li].endswith("比对时先看差异是不是注释。"), M[li][-40:]
M[li] = M[li] + PARA
assert M[li].count("Round 324 五笔数据") == 1
xl = [i for i, x in enumerate(M) if x.strip().startswith("分轮记录见第 323 轮 ")]
assert len(xl) == 1, xl
xl = xl[0]
assert M[xl].count("round-323") == 2, M[xl]
M[xl] = M[xl].replace("第 323 轮", "第 324 轮").replace("round-323.md", "round-324.md").replace(">round-323<", ">round-324<")
assert M[xl].count("round-324") == 2, M[xl]
assert "323" not in M[xl], M[xl]
outi = "\n".join(M)

print("map", len(outm.encode()), len(outm.encode()) - 107376)
print("now", len(outn.encode()), len(outn.encode()) - 21796)
print("index", len(outi.encode()), len(outi.encode()) - 42325)
print("sum", len(outm.encode()) + len(outn.encode()) + len(outi.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

MP.write_text(outm, encoding="utf-8")
NP.write_text(outn, encoding="utf-8")
IP.write_text(outi, encoding="utf-8")
print("written")
