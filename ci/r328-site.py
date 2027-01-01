import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

U = "\u3000"
G = "https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/"

ROW = ("<tr><td>327</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、"
       "<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、"
       "<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-327.md</code>、<code>docs/rounds/sums-audit.md</code>、"
       "<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>"
       "<td>索引两页接上第 326 行、补记页到 128,331、主索引 136,983、份数句到二百九十二份；"
       "站点三页一笔到 110,240 / 21,856 / 44,137，Now 四卡换 326–323、台账句到一百七十七条、十二万八千三百三十一字节；"
       "四份描述型台账按逐页现量收口到十六页合计 414,167，合计自此只由现量相加，上一轮那个数只当参照；"
       "建档 3,968；对账页表末补 R327 一行；两段表后句连着第八轮一起推（326 与 325），差一轮的缺口照旧挂着</td></tr>")

CARD = ("<li><a class=\"round\" href=\"" + G + "round-327.md\"><b>Round 327</b>" + U +
        "索引两页接上第 326 行、份数句到二百九十二份（<code>1215a28</code>）；"
        "站点三页一笔到 110,240 / 21,856 / 44,137（<code>ad5cc82</code>）；"
        "四份描述型台账按现量收口到 414,167（<code>53b76fa</code> / <code>557467a</code>）；"
        "建档 3,968（<code>1b202ee</code>）与对账页表末一行（<code>efbf407</code>）；"
        "合计换现量之后第一次跑，三处数全等。</li>")

LATEST = (" Round 327 七笔、两仓：索引两页接上第 326 行、到 128,331 与 136,983（<code>1215a28</code>）；"
          "站点三页一笔到 110,240 / 21,856 / 44,137（<code>ad5cc82</code>），map 补第 326 行、两段表后句一起推到 326 与 325，"
          "now 四卡换 326–323；四份描述型台账按现量口径分两支收口到 414,167（<code>53b76fa</code> / <code>557467a</code>），"
          "建档 3,968（<code>1b202ee</code>），另在对账页表末补 R327 一行（<code>efbf407</code>）。"
          "另记：合计改作「只认现量相加」之后第一次跑，干跑打印、落地量与台账三处全等；"
          "map 的两段表后句与 now 的 <code>&lt;ul class=\"now\"&gt;</code> 行首都带四个空格，按行首对齐断言零命中，得先 <code>lstrip()</code>。")

M = (ROOT / "map.html").read_text(encoding="utf-8")
ML = M.split("\n")
assert sum(l.count("<table") for l in ML) == 4, sum(l.count("<table") for l in ML)
assert sum(l.count("</table>") for l in ML) == 4, sum(l.count("</table>") for l in ML)
hit = [i for i, l in enumerate(ML) if l.startswith("<tr><td>326</td>")]
assert len(hit) == 1, ("row 326", hit)
i = hit[0]
assert ML[i + 1] == "    </table>", repr(ML[i + 1][:30])
assert "<tr><td>327</td>" not in M
ML.insert(i + 1, ROW)
assert ML[i + 1].startswith("<tr><td>327</td>") and ML[i + 2] == "    </table>"
assert sum(l.count("</table>") for l in ML) == 4

ps = [k for k, l in enumerate(ML) if l.lstrip().startswith('<p style="margin-top:14px">') and "表已排到第" in l]
assert len(ps) == 2, ("paragraph count", ps)
p1 = [k for k in ps if "表已排到第 326 行" in ML[k]]
p2 = [k for k in ps if "表已排到第 325 行" in ML[k]]
assert len(p1) == 1 and len(p2) == 1, (p1, p2)
p1, p2 = p1[0], p2[0]
assert ML[p1].count("第 326 行是 Round 327 补的，") == 1
assert ML[p2].count("第 325 行是 Round 326 补的，") == 1
ML[p1] = ML[p1].replace("表已排到第 326 行", "表已排到第 327 行").replace(
    "第 326 行是 Round 327 补的，", "第 326 行是 Round 327 补的，第 327 行是 Round 328 补的，")
ML[p2] = ML[p2].replace("表已排到第 325 行", "表已排到第 326 行").replace(
    "第 325 行是 Round 326 补的，", "第 325 行是 Round 326 补的，第 326 行是 Round 327 补的，")
assert ML[p1].count("表已排到第 327 行") == 1 and ML[p1].count("第 327 行是 Round 328 补的") == 1
assert ML[p2].count("表已排到第 326 行") == 1 and ML[p2].count("第 326 行是 Round 327 补的") == 1
out_map = "\n".join(ML)
assert out_map.count("表已排到第 327 行") == 1
assert out_map.count("表已排到第 326 行") == 1

N = (ROOT / "now.html").read_text(encoding="utf-8")
NL = N.split("\n")
uls = [k for k, l in enumerate(NL) if l.strip() == '<ul class="now">']
assert len(uls) == 3, uls
cards_ul = [k for k in uls if any('class="round" href' in NL[x] for x in range(k + 1, k + 4))]
assert len(cards_ul) == 1, cards_ul
u = cards_ul[0]
cards = [k for k in range(u + 1, u + 6) if 'class="round" href' in NL[k]]
assert len(cards) == 4, cards
assert cards == [u + 1, u + 2, u + 3, u + 4]
assert "round-326.md" in NL[cards[0]] and "round-323.md" in NL[cards[3]]
assert NL[u + 5] == "    </ul>", repr(NL[u + 5][:20])
assert "round-327.md" not in N
NL.insert(cards[0], CARD)
after = [k for k in range(u + 1, u + 6) if 'class="round" href' in NL[k]]
assert len(after) == 5, after
drop = "round-323.md"
del_idx = [k for k in after if drop in NL[k]]
assert len(del_idx) == 1, del_idx
del NL[del_idx[0]]
final = [k for k in range(u + 1, u + 6) if 'class="round" href' in NL[k]]
assert len(final) == 4, final
seq = [NL[k].split("rounds/")[1][:9] for k in final]
assert seq == ["round-327", "round-326", "round-325", "round-324"], seq
assert NL[u + 5] == "    </ul>", repr(NL[u + 5][:20])

t = [k for k, l in enumerate(NL) if l.startswith("      <li><b>台账</b><span>")]
assert len(t) == 1, t
ti = t[0]
assert len(NL[ti].encode()) == 409, len(NL[ti].encode())
assert "round-326.md" in NL[ti] and "二百九十一份" in NL[ti] and "一百七十七条" in NL[ti]
assert "十二万八千三百三十一字节" in NL[ti] and "第 326 行" in NL[ti]
NL[ti] = (NL[ti].replace("round-326.md", "round-327.md")
          .replace("二百九十一份", "二百九十二份")
          .replace("一百七十七条", "一百七十八条")
          .replace("十二万八千三百三十一字节", "十二万九千八百七十八字节")
          .replace("第 326 行", "第 327 行"))
assert "round-327.md" in NL[ti] and "二百九十二份" in NL[ti] and "一百七十八条" in NL[ti]
assert "十二万九千八百七十八字节" in NL[ti] and "第 327 行" in NL[ti]
assert "一百七十七条" not in NL[ti] and "第 326 行" not in NL[ti]
out_now = "\n".join(NL)

I = (ROOT / "index.html").read_text(encoding="utf-8")
IL = I.split("\n")
assert IL[126].startswith("    <b>Latest:</b> ")
assert IL[126].endswith("逐笔数一遍才认出来。"), repr(IL[126][-30:])
assert IL[128].startswith("    分轮记录见第 326 轮 ")
assert I.count("round-326") == 2, I.count("round-326")
IL[126] = IL[126] + LATEST
IL[128] = ("    分轮记录见第 327 轮 <a href=\"" + G + "round-327.md\">round-327</a>。")
out_index = "\n".join(IL)
assert out_index.count("round-327") == 2, out_index.count("round-327")
assert out_index.count("round-326") == 0, out_index.count("round-326")

if os.environ.get("DRY"):
    print("map", len(M.encode()), "->", len(out_map.encode()))
    print("now", len(N.encode()), "->", len(out_now.encode()))
    print("index", len(I.encode()), "->", len(out_index.encode()))
    sys.exit(0)

(ROOT / "map.html").write_text(out_map, encoding="utf-8")
(ROOT / "now.html").write_text(out_now, encoding="utf-8")
(ROOT / "index.html").write_text(out_index, encoding="utf-8")
print("map", len(out_map.encode()))
print("now", len(out_now.encode()))
print("index", len(out_index.encode()))
