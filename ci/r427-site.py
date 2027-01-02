#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R427 站点笔：map 补第 421、422 两行并续链尾；now 四卡换 426–423、台账句推到
round-426.md／三百九十一份／二百七十一条／230,380 字节／第 423 行；index 的 Latest
续 R425、R426 两段、末行改指 round-426。

改前长度一律在任何写操作之前取。DRY=1 只打印不落盘。
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "map.html"
NOW = ROOT / "now.html"
INDEX = ROOT / "index.html"

EXPECT = {"map.html": 183856, "now.html": 21791, "index.html": 86380}

R421 = (
    '<tr><td>421</td><td><code>docs/ci/r425-index.py</code>、<code>ci/r425-site.py</code>、'
    '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/rounds/round-425.md</code>、<code>map.html</code>、<code>now.html</code>、'
    '<code>index.html</code></td><td>将 R423、R424 两轮欠下的索引与站点两笔补齐、末者建档：'
    '索引两页到 228,722 与 207,368（<code>d73093d</code>）、站点三页到 183,856 / 21,791 / 86,380'
    '（<code>ad8de22</code>），<code>map.html</code> 补第 419、420 行、<code>now.html</code> 四卡换 424–421；'
    '十六页合计 527,829 → 529,961；建档 6,982（<code>fbe605d</code>）</td></tr>'
)

R422 = (
    '<tr><td>422</td><td><code>docs/ci/r426-ledgers.py</code>、<code>docs/publish-checks.md</code>、'
    '<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
    '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、'
    '<code>docs/rounds/round-426.md</code></td><td>将五份描述型台账对齐到 R425 截面：'
    '核对单到 173,354（新起 <code>### Round 425</code> 章）、短链总账到 88,601、'
    '阅读地图到 130,627、导航审计到 90,483、对账页到 8,497，五份合计 486,035 → 491,562'
    '（<code>6e16cd5</code>）；建档 6,718（<code>8735d11</code>，字节与 sha1 双等）</td></tr>'
)

CARD426 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-426.md">'
    '<b>Round 426</b>\u3000将五份描述型台账推到 R425 截面：核对单到 173,354（新起 '
    '<code>### Round 425</code> 章）、短链总账到 88,601、阅读地图到 130,627、导航审计到 90,483、'
    '对账页到 8,497，五文件一笔落库（<code>6e16cd5</code>）；建档 6,718（<code>8735d11</code>，'
    '字节与 sha1 双等）。</a></li>'
)

CARD425 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-425.md">'
    '<b>Round 425</b>\u3000将 R423、R424 两轮欠下的索引与站点两笔补齐、末者建档：索引两页到 '
    '228,722 与 207,368（<code>d73093d</code>）、站点三页到 183,856 / 21,791 / 86,380'
    '（<code>ad8de22</code>），<code>map.html</code> 补第 419、420 行、<code>now.html</code> 四卡换 424–421；'
    '十六页合计 527,829 → 529,961；建档 6,982（<code>fbe605d</code>）。</a></li>'
)

SEG425 = (
    ' Round 425 将 R423、R424 两轮欠下的索引与站点两笔补齐、末者建档：索引两页到 228,722 与 207,368'
    '（<code>d73093d</code>）、站点三页到 183,856 / 21,791 / 86,380（<code>ad8de22</code>），'
    '<code>map.html</code> 补第 419、420 行、<code>now.html</code> 四卡换 424–421；'
    '十六页合计 527,829 → 529,961；建档 6,982（<code>fbe605d</code>）。'
)

SEG426 = (
    ' Round 426 将五份描述型台账推到 R425 截面：核对单到 173,354（新起 <code>### Round 425</code> 章）、'
    '短链总账到 88,601、阅读地图到 130,627、导航审计到 90,483、对账页到 8,497（<code>6e16cd5</code>）；'
    '建档 6,718（<code>8735d11</code>，字节与 sha1 双等）；十六页合计仍 529,961。'
)


def main() -> int:
    dry = os.environ.get("DRY") == "1"
    sizes0 = {}
    raws = {}
    for f in (MAP, NOW, INDEX):
        raws[f.name] = f.read_text(encoding="utf-8")
        sizes0[f.name] = len(raws[f.name].encode())

    print("改前：map %d / now %d / index %d"
          % (sizes0["map.html"], sizes0["now.html"], sizes0["index.html"]))
    for k, v in EXPECT.items():
        assert sizes0[k] == v, "%s 改前字节不是 %d" % (k, v)

    # ---------- map.html ----------
    M = raws["map.html"].split("\n")
    assert M[598] == "    </table>", repr(M[598])
    assert M[597].startswith("<tr><td>420</td>"), repr(M[597][:24])
    assert M[596].startswith("<tr><td>419</td>"), repr(M[596][:24])
    n_sub0 = raws["map.html"].count("<tr><td>")
    n_row0 = sum(1 for x in M if x.startswith("<tr><td>"))
    assert (n_sub0, n_row0) == (432, 308), (n_sub0, n_row0)

    mt = "\n".join(M[:598] + [R421, R422] + M[598:])
    assert mt.count("表已排到第 420 行") == 1
    mt = mt.replace("表已排到第 420 行", "表已排到第 422 行")
    old_chain = "第 420 行是 Round 424 补的，落点与一句话都取自"
    new_chain = ("第 420 行是 Round 424 补的，第 421 行是 Round 425 补的，"
                 "第 422 行是 Round 426 补的，落点与一句话都取自")
    assert mt.count(old_chain) == 1, mt.count(old_chain)
    mt = mt.replace(old_chain, new_chain)
    assert mt.count(R421) == 1 and mt.count(R422) == 1
    assert mt.count("<tr><td>") == 434
    assert sum(1 for x in mt.split("\n") if x.startswith("<tr><td>")) == 310

    # ---------- now.html ----------
    N = raws["now.html"].split("\n")
    assert N[110] == "    </ul>", repr(N[110])
    assert "round-424.md" in N[106] and "<b>Round 424</b>" in N[106]
    assert "round-423.md" in N[107] and "<b>Round 423</b>" in N[107]
    old_dash = N[95]
    for a, b in (
        ("round-424.md", "round-426.md"),
        ("共三百八十九份", "共三百九十一份"),
        ("二百六十九条、二十二万八千七百二十二字节，已排到第 421 行",
         "二百七十一条、二十三万零三百八十字节，已排到第 423 行"),
    ):
        assert old_dash.count(a) == 1, (a, old_dash.count(a))
        old_dash = old_dash.replace(a, b)
    nt_lines = N[:106] + [CARD426, CARD425, N[106], N[107]] + N[110:]
    nt_lines[95] = old_dash
    assert sum(1 for x in nt_lines if '<li><a class="round"' in x) == 4, "卡片不是四张"
    order = [x[x.find("<b>Round "):x.find("</b>")] for x in nt_lines if '<li><a class="round"' in x]
    assert order == ["<b>Round 426", "<b>Round 425", "<b>Round 424", "<b>Round 423"], order
    nt = "\n".join(nt_lines)
    assert nt.count("    </ul>") == 3

    # ---------- index.html ----------
    I = raws["index.html"].split("\n")
    assert I[126].endswith("十六页合计仍 527,829。"), repr(I[126][-40:])
    assert I[128].count("round-424") == 2 and I[128].count("第 424 轮") == 1
    il = list(I)
    il[126] = il[126] + SEG425 + SEG426
    il[128] = il[128].replace("round-424", "round-426").replace("第 424 轮", "第 426 轮")
    it = "\n".join(il)
    assert it.count("Round 425") >= 1 and it.count("Round 426") >= 1

    outs = {"map.html": mt, "now.html": nt, "index.html": it}
    for name in outs:
        n0, n1 = sizes0[name], len(outs[name].encode())
        print("%s：%d → %d（%+d，元素 %d → %d）"
              % (name, n0, n1, n1 - n0, len(raws[name].split("\n")), len(outs[name].split("\n"))))
    print("map 行宽：R421 %d / R422 %d" % (len(R421.encode()), len(R422.encode())))
    print("now 卡宽：C426 %d / C425 %d（旧 454 / 495）"
          % (len(CARD426.encode()), len(CARD425.encode())))

    if dry:
        print("DRY：不落盘")
        return 0
    for f in (MAP, NOW, INDEX):
        f.write_text(outs[f.name], encoding="utf-8")
    print("已落盘")
    return 0


if __name__ == "__main__":
    sys.exit(main())
