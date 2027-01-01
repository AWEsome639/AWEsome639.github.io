import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SB = "\u3000"

# ---------- map.html ----------
mp = ROOT / "map.html"
M0 = mp.read_text()
ML = M0.split("\n")
assert M0.count("<table") == 4, M0.count("<table")
assert M0.count("</table>") == 4, M0.count("</table>")
assert ML[495].startswith("<tr><td>318</td>"), ML[495][:40]
assert ML[496].strip() == "</table>", ML[496]
assert ML[495].count("round-318.md") == 1
assert M0.count("<tr><td>319</td>") == 0

ROW319 = ("<tr><td>319</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、"
          "<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、"
          "<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-319.md</code>、<code>docs/ci/</code>、"
          "<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>"
          "<td>索引两页接上第 318 行、补记页到 116,953、主索引 126,930、份数句到二百八十三份；"
          "站点三页一笔到 102,731 / 21,811 / 39,254，Now 四卡换 315–318、台账句到一百六十九条、十一万六千九百五十三字节；"
          "四份描述型台账分两支收口到十六页合计 401,730；建档 2,869；"
          "这一轮补上第六节长表一直缺的闭合标签，页内四处开、只三处合，浏览器自己兜住，谁都没看出来</td></tr>")

ML = ML[:496] + [ROW319] + ML[496:]
NEW = "\n".join(ML)
assert NEW.count("<tr><td>319</td>") == 1
assert NEW.count("</table>") == 4
assert NEW.count("<table") == 4

NL = NEW.split("\n")
# 两段表后句：按内容找，不按位置
p1 = [i for i, l in enumerate(NL) if l.lstrip().startswith('<p style="margin-top:14px">表已排到第 318 行')]
p2 = [i for i, l in enumerate(NL) if l.lstrip().startswith('<p style="margin-top:14px">表已排到第 317 行')]
assert len(p1) == 1 and len(p2) == 1, (p1, p2)
i1, i2 = p1[0], p2[0]
assert i1 < i2
gap = "第 296 行是 Round 297 补的，第 298 行是 Round 299 补的，"
assert NL[i1].count(gap) == 1
assert NL[i2].count(gap) == 1
NL[i1] = NL[i1].replace(gap, "第 296 行是 Round 297 补的，第 297 行是 Round 298 补的，第 298 行是 Round 299 补的，", 1)
NL[i2] = NL[i2].replace(gap, "第 296 行是 Round 297 补的，第 297 行是 Round 298 补的，第 298 行是 Round 299 补的，", 1)
assert NL[i1].count("表已排到第 318 行") == 1
NL[i1] = NL[i1].replace("表已排到第 318 行", "表已排到第 319 行", 1)
t1 = "第 318 行是 Round 319 补的，落点"
assert NL[i1].count(t1) == 1
NL[i1] = NL[i1].replace(t1, "第 318 行是 Round 319 补的，第 319 行是 Round 320 补的，落点", 1)
assert NL[i2].count("表已排到第 317 行") == 1
NL[i2] = NL[i2].replace("表已排到第 317 行", "表已排到第 318 行", 1)
t2 = "第 317 行是 Round 318 补的，落点"
assert NL[i2].count(t2) == 1
NL[i2] = NL[i2].replace(t2, "第 317 行是 Round 318 补的，第 318 行是 Round 319 补的，落点", 1)
MAPNEW = "\n".join(NL)
assert MAPNEW.count("表已排到第 319 行") == 1
assert MAPNEW.count("表已排到第 318 行") == 1
assert MAPNEW.count("第 297 行是 Round 298 补的") == 2
assert MAPNEW.count("第 319 行是 Round 320 补的") == 1

# ---------- now.html ----------
np = ROOT / "now.html"
N0 = np.read_text()
NLS = N0.split("\n")
assert N0.count("round-318.md") == 2, N0.count("round-318.md")
assert NLS[95].count("round-318.md") == 1 and "二百八十三份" in NLS[95]
assert NLS[95].count("十一万六千九百五十三字节") == 1 and NLS[95].count("第 318 行") == 1
led = NLS[95]
for a, b in [("round-318.md", "round-319.md"), ("二百八十三份", "二百八十四份"),
             ("一百六十九条", "一百七十条"), ("十一万六千九百五十三字节", "十一万八千四百六十八字节"),
             ("第 318 行", "第 319 行")]:
    assert led.count(a) == 1, a
    led = led.replace(a, b, 1)
NLS[95] = led

CARD319 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-319.md">'
           '<b>Round 319</b>' + SB + '索引两页接上第 318 行、份数句到二百八十三份（<code>cd49ace</code>）；'
           '站点三页一笔到 102,731 / 21,811 / 39,254（<code>38399b3</code>）；'
           '四份描述型台账分两支收口到 401,730（<code>1a47560</code> / <code>f24a5bf</code>）；'
           '建档 2,869（<code>c7df5da</code>）；另补上 map 长表一直缺的闭合标签。</li>')

cards = [i for i, l in enumerate(NLS) if l.startswith('<li><a class="round" href')]
assert len(cards) == 4, cards
assert NLS[cards[0]].count("Round 318") == 1
assert NLS[cards[3]].count("Round 315") == 1
NLS.insert(cards[0], CARD319)
drop = [i for i, l in enumerate(NLS) if l.startswith('<li><a class="round" href') and "<b>Round 315</b>" in l]
assert len(drop) == 1, drop
del NLS[drop[0]]
NOWNEW = "\n".join(NLS)
cards2 = [l for l in NOWNEW.split("\n") if l.startswith('<li><a class="round" href')]
assert len(cards2) == 4
assert [l.split("<b>Round ")[1][:3] for l in cards2] == ["319", "318", "317", "316"]
assert NOWNEW.count("round-319.md") == 2, NOWNEW.count("round-319.md")
assert NOWNEW.count("round-318.md") == 1
assert NOWNEW.count("round-315.md") == 0
assert NOWNEW.count("十一万八千四百六十八字节") == 1

# ---------- index.html ----------
ip = ROOT / "index.html"
I0 = ip.read_text()
ILS = I0.split("\n")
assert ILS[126].startswith("    <b>Latest:</b> "), repr(ILS[126][:30])
assert ILS[126].endswith("续行之前先把上一行读全。")
SEG = (" Round 319 六笔数据全中，另修两处结构：索引两页到 116,953 / 126,930（<code>cd49ace</code>）；"
       "站点三页一笔到 102,731 / 21,811 / 39,254（<code>38399b3</code>），"
       "map 这轮补上第六节长表一直缺的 <code>&lt;/table&gt;</code>（页内四处开、只三处合），"
       "两段表后句也一起推到 318；四份描述型台账分两支收口到 401,730（<code>1a47560</code> / <code>f24a5bf</code>），"
       "建档 2,869（<code>c7df5da</code>）。另记：同页两段几乎一样的说明，只按位置改一段，另一段就永远差一轮。")
assert ILS[126].count("Round 319") == 0
ILS[126] = ILS[126] + SEG
assert ILS[128].count("318") == 3, ILS[128].count("318")
ILS[128] = ILS[128].replace("318", "319")
assert ILS[128].count("319") == 3 and ILS[128].count("318") == 0
IDXNEW = "\n".join(ILS)
assert IDXNEW.count("round-319.md") == 1
assert IDXNEW.count("Round 319") == 1, IDXNEW.count("Round 319")

print("map", len(M0.encode()), "->", len(MAPNEW.encode()))
print("now", len(N0.encode()), "->", len(NOWNEW.encode()))
print("index", len(I0.encode()), "->", len(IDXNEW.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

mp.write_text(MAPNEW)
np.write_text(NOWNEW)
ip.write_text(IDXNEW)
print("written")
