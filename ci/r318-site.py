import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "map.html"
NOW = ROOT / "now.html"
IDX = ROOT / "index.html"
SB = "\u3000"

# ---------- map.html ----------
MT = MAP.read_text()
M = MT.split("\n")
assert M[493].startswith("<tr><td>316</td>"), M[493][:30]
assert M[494].strip() == "</table>", repr(M[494])

ROW = ('<tr><td>317</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
       '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
       '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
       '<code>docs/rounds/round-317.md</code>、<code>docs/ci/</code>、<code>map.html</code>、'
       '<code>now.html</code>、<code>index.html</code></td><td>'
       '索引两页接上第 316 行、补记页到 114,001、主索引 124,009、份数句到二百八十一份；'
       '站点三页一笔到 98,998 / 21,866 / 38,100，Now 四卡换 313–316、台账句到一百六十七条、'
       '十一万四千零一字节；四份描述型台账分两支收口到十六页合计 396,898；建档 3,009；'
       '这一轮补齐主索引里被截断的第 316 行，两处坑都在缩进与行内处数上，别用眼睛数</td></tr>')

n317row = MT.count("<tr><td>317</td>")
new_m = M[:494] + [ROW] + M[494:]

P = M[495]
assert P.startswith('    <p style="margin-top:14px">表已排到第 316 行'), P[:60]
assert P.count("第 315 行是 Round 316 补的，第 316 行是 Round 317 补的，") == 1
p_new = P.replace("表已排到第 316 行", "表已排到第 317 行", 1)
p_new = p_new.replace("第 316 行是 Round 317 补的，",
                      "第 316 行是 Round 317 补的，第 317 行是 Round 318 补的，", 1)
assert p_new.count("第 317 行") == P.count("第 317 行") + 2, p_new.count("第 317 行")
new_m[495] = p_new
new_mt = "\n".join(new_m)
assert new_mt.count("<tr><td>317</td>") == n317row + 1
assert new_mt.endswith("\n")

# ---------- now.html ----------
NT = NOW.read_text()
N = NT.split("\n")
LED = ('      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，现写到 '
       '<code>round-316.md</code>（R36 起共二百八十一份），另有一份主索引和一份 153 起的补记'
       '（一百六十七条、十一万四千零一字节，已排到第 316 行）；'
       '主台账从 Round 1 记到 Round 35，拆分计划已经写在索引的末尾。</span></li>')
assert N[95] == LED, repr(N[95][:60])
led_new = (LED.replace("<code>round-316.md</code>", "<code>round-317.md</code>", 1)
              .replace("共二百八十一份", "共二百八十二份", 1)
              .replace("一百六十七条", "一百六十八条", 1)
              .replace("十一万四千零一字节", "十一万五千四百三十九字节", 1)
              .replace("已排到第 316 行", "已排到第 317 行", 1))
assert led_new.count("317") == 2, led_new.count("317")

cards = [i for i in range(len(N)) if N[i].startswith("<li><a class=\"round\" href=")]
assert len(cards) == 4, len(cards)
assert N[cards[0]].count("round-316.md") == 1, cards
CARD = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
        'round-317.md"><b>Round 317</b>' + SB +
        '索引两页接上第 316 行、份数句到二百八十一份（<code>f1f940f</code>）；'
        '站点三页一笔到 98,998 / 21,866 / 38,100（<code>eed9376</code>）；'
        '四份描述型台账分两支收口到 396,898（<code>36d00f7</code> / <code>9679996</code>）；'
        '建档 3,009（<code>8889d34</code>）；另记：缩进别照着眼睛抄，行内处数先摊开数。</li>')
new_n = N[:cards[0]] + [CARD] + N[cards[0]:]
new_n[95] = led_new
cards2 = [i for i in range(len(new_n)) if new_n[i].startswith("<li><a class=\"round\" href=")]
assert len(cards2) == 5, len(cards2)
drop = [i for i in cards2 if "round-313.md" in new_n[i]]
assert len(drop) == 1, drop
del new_n[drop[0]]
cards3 = [i for i in range(len(new_n)) if new_n[i].startswith("<li><a class=\"round\" href=")]
assert len(cards3) == 4, len(cards3)
assert new_n[cards3[0]].count("round-317.md") == 1
assert new_n[cards3[3]].count("round-314.md") == 1, new_n[cards3[3]][:60]
new_nt = "\n".join(new_n)
assert new_nt.endswith("\n")

# ---------- index.html ----------
IT = IDX.read_text()
I = IT.split("\n")
assert I[125].strip() == '<div class="latest">'
assert I[126].strip().startswith("<b>Latest:</b> "), I[126][:40]
assert "<code>230bc43</code>）。另记：整页计数先解量，别猜。" in I[126]
SEG = (' Round 317 五笔数据一次全中，坑却也都在「眼睛看出来的数」上：站点那支头一版将缩进手写成五个空格、'
       '实际四个（改 <code>lstrip()</code> 认字才过），首页末行里的 315 看着两处、实际三处；'
       '索引两页到 114,001 / 124,009（<code>f1f940f</code>）；'
       '站点三页一笔到 98,998 / 21,866 / 38,100（<code>eed9376</code>），now 连着两轮往短里走；'
       '四份描述型台账分两支收口到 396,898（<code>36d00f7</code> / <code>9679996</code>），'
       '建档 3,009（<code>8889d34</code>）。另记：缩进与处数都别用眼睛数。')
new_i = I[:]
new_i[126] = I[126] + SEG
assert new_i[126].count("Round 317") == 1, new_i[126].count("Round 317")
assert I[128].count("316") == 3, I[128].count("316")
L128 = ('    分轮记录见第 317 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
        'round-317.md">round-317</a>。')
assert I[128].strip().startswith("分轮记录见第 316 轮"), I[128][:40]
new_i[128] = L128
new_it = "\n".join(new_i)
assert new_it.count("round-317.md") == IT.count("round-317.md") + 1, new_it.count("round-317.md")
assert new_it.endswith("\n")

if os.environ.get("DRY"):
    print("map", len(MT.encode()), "->", len(new_mt.encode()))
    print("now", len(NT.encode()), "->", len(new_nt.encode()))
    print("index", len(IT.encode()), "->", len(new_it.encode()))
    sys.exit(0)

MAP.write_text(new_mt)
NOW.write_text(new_nt)
IDX.write_text(new_it)
print("map", len(new_mt.encode()))
print("now", len(new_nt.encode()))
print("index", len(new_it.encode()))
