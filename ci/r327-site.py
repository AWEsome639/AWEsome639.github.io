import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SP = "\u3000"

ROW = """<tr><td>326</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-326.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 325 行、补记页到 126,814、主索引 135,580、份数句到二百九十一份；站点三页一笔到 109,173 / 21,803 / 43,620，Now 四卡换 325–322、台账句到一百七十六条、十二万八千三百三十一字节；四份描述型台账分两支收口到十六页合计 412,530，按逐页现量复算，前几轮各高记的六十六字节已订正；建档 2,870；另开对账页 3,405，将合计的现量链钉住；两段表后句连着第七轮一起推（326 与 325），差一轮的缺口照旧挂着</td></tr>"""

CARD = "".join([
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-326.md"><b>Round 326</b>',
    SP,
    "索引两页接上第 325 行、份数句到二百九十一份（<code>809cdc8</code>）；站点三页一笔到 109,173 / 21,803 / 43,620（<code>f206145</code>）；四份描述型台账分两支收口到 412,530（<code>d9cc57a</code> / <code>035aa1f</code>）；建档 2,870（<code>0abd9e6</code>）与对账页 3,405（<code>e7a630e</code>）；合计连错六轮，逐笔数过才认出来。</li>",
])

LATEST = """ Round 326 六笔、两仓：索引两页接上第 325 行，站点三页一笔推到 109,173 / 21,803 / 43,620（<code>f206145</code>），四份台账收口到 412,530（<code>d9cc57a</code> / <code>035aa1f</code>），建档 2,870（<code>0abd9e6</code>），另开对账页 3,405（<code>e7a630e</code>）；十六页现量 412,530。另记：合计从 Round 320 起五轮各高记六十六字节、末一轮少记一千，两条叠着连符号都翻，直到将 R313 之后的提交逐笔数一遍才认出来。"""

# 1. map.html
p = ROOT / "map.html"
s = p.read_text(encoding="utf-8")
M = s.split("\n")
assert s.count("<table") == 4 and s.count("</table>") == 4
hit = [i for i, l in enumerate(M) if l.startswith("<tr><td>325</td>")]
assert len(hit) == 1, ("row 325", hit)
i = hit[0]
assert M[i + 1] == "    </table>", repr(M[i + 1][:40])
assert "<tr><td>326</td>" not in s
M.insert(i + 1, ROW)
assert M[i + 1].startswith("<tr><td>326</td>") and M[i + 2] == "    </table>"

p1 = [j for j, l in enumerate(M) if l.lstrip().startswith('<p style="margin-top:14px">') and "表已排到第 325 行" in l]
p2 = [j for j, l in enumerate(M) if l.lstrip().startswith('<p style="margin-top:14px">') and "表已排到第 324 行" in l]
assert len(p1) == 1 and len(p2) == 1, (p1, p2)
assert M[p1[0]].count("第 325 行是 Round 326 补的，") == 1
assert M[p2[0]].count("第 324 行是 Round 325 补的，") == 1
M[p1[0]] = M[p1[0]].replace("表已排到第 325 行", "表已排到第 326 行").replace(
    "第 325 行是 Round 326 补的，", "第 325 行是 Round 326 补的，第 326 行是 Round 327 补的，")
M[p2[0]] = M[p2[0]].replace("表已排到第 324 行", "表已排到第 325 行").replace(
    "第 324 行是 Round 325 补的，", "第 324 行是 Round 325 补的，第 325 行是 Round 326 补的，")
out_map = "\n".join(M)
assert out_map.count("<table") == 4 and out_map.count("</table>") == 4
assert out_map.count("<tr><td>326</td>") == 1
assert out_map.count("表已排到第 326 行") == 1 and out_map.count("表已排到第 325 行") == 1

# 2. now.html
q = ROOT / "now.html"
t = q.read_text(encoding="utf-8")
N = t.split("\n")
led = N[95]
assert led.startswith('      <li><b>台账</b><span>') and len(led.encode()) == 406, (len(led.encode()), led[:40])
for a, b in [("round-325.md", "round-326.md"), ("共二百九十份", "共二百九十一份"),
             ("一百七十六条", "一百七十七条"), ("十二万六千八百一十四字节", "十二万八千三百三十一字节"),
             ("已排到第 325 行", "已排到第 326 行")]:
    assert led.count(a) == 1, (a, led.count(a))
    led = led.replace(a, b)
N[95] = led

uls = [j for j, l in enumerate(N) if l.strip() == '<ul class="now">']
assert len(uls) == 3, uls
pick = [u for u in uls if any('class="round" href' in N[k] for k in range(u + 1, min(u + 4, len(N))))]
assert len(pick) == 1, ("card ul", pick)
first = pick[0]
cards = [j for j in range(first + 1, len(N)) if 'class="round" href' in N[j]]
assert len(cards) == 4, ("cards before", cards)
assert cards == list(range(cards[0], cards[0] + 4))
N.insert(cards[0], CARD)
gone = [j for j in range(first + 2, len(N)) if 'class="round" href' in N[j] and "round-322.md" in N[j]]
assert len(gone) == 1, ("card 322", gone)
del N[gone[0]]
cards2 = [j for j in range(first + 1, len(N)) if 'class="round" href' in N[j]]
assert len(cards2) == 4, ("cards after", cards2)
nums = [N[j].split("rounds/")[1][:9] for j in cards2]
assert nums == ["round-326", "round-325", "round-324", "round-323"], nums
out_now = "\n".join(N)

# 3. index.html
r = ROOT / "index.html"
u = r.read_text(encoding="utf-8")
I = u.split("\n")
assert I[126].startswith("    <b>Latest:</b> ") and I[126].endswith("抓到第 1206 字节。"), repr(I[126][-30:])
assert I[126].count("Round 326") == 0
I[126] = I[126] + LATEST
assert I[128].startswith("    分轮记录见第 325 轮 ") and I[128].count("round-325") == 2, I[128]
I[128] = ('    分轮记录见第 326 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-326.md">round-326</a>。')
out_index = "\n".join(I)
assert out_index.count("round-326") == 2, out_index.count("round-326")

if os.environ.get("DRY"):
    print("map", len(s.encode()), "->", len(out_map.encode()))
    print("now", len(t.encode()), "->", len(out_now.encode()))
    print("index", len(u.encode()), "->", len(out_index.encode()))
    sys.exit(0)

p.write_text(out_map, encoding="utf-8")
q.write_text(out_now, encoding="utf-8")
r.write_text(out_index, encoding="utf-8")
print("map", len(out_map.encode()))
print("now", len(out_now.encode()))
print("index", len(out_index.encode()))
