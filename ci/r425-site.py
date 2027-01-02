#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R425 站点笔：map 补第 419、420 两行并续链尾；now 四卡换 424–421、台账句推到
round-424.md／三百八十九份／二百六十九条／228,722 字节／第 421 行；index 的 Latest
续 R423、R424 两段、末行改指 round-424。

改前长度一律在任何写操作之前取。DRY=1 只打印不落盘。
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "map.html"
NOW = ROOT / "now.html"
INDEX = ROOT / "index.html"

EXPECT = {"map.html": 182471, "now.html": 21772, "index.html": 85652}

R419 = (
    '<tr><td>419</td><td><code>docs/ci/r423-index.py</code>、<code>ci/r423-site.py</code>、'
    '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/rounds/round-423.md</code>、<code>map.html</code>、<code>now.html</code>、'
    '<code>index.html</code></td><td>将 R421、R422 两轮欠下的索引与站点两笔补齐、末者建档：'
    '索引两页到 227,061 与 206,215（<code>620b412</code>）、站点三页到 182,471 / 21,772 / 85,652'
    '（<code>74d96b4</code>），<code>map.html</code> 补第 417、418 行、<code>now.html</code> 四卡换 422–419；'
    '十六页合计 525,855 → 527,829；建档 6,412（<code>969f1fd</code>）</td></tr>'
)

R420 = (
    '<tr><td>420</td><td><code>docs/ci/r424-ledgers.py</code>、<code>docs/publish-checks.md</code>、'
    '<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
    '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、'
    '<code>docs/rounds/round-424.md</code></td><td>将五份描述型台账对齐到 R423 截面：'
    '核对单到 170,364（新起 <code>### Round 423</code> 章）、短链总账到 87,989、'
    '阅读地图到 129,841、导航审计到 89,417、对账页到 8,424，五份合计 480,825 → 486,035'
    '（<code>3613ddb</code>）；建档 6,612（<code>5e85fe2</code>，字节与 sha1 双等）</td></tr>'
)

CARD424 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-424.md">'
    '<b>Round 424</b>\u3000将五份描述型台账推到 R423 截面：核对单到 170,364（新起 '
    '<code>### Round 423</code> 章）、短链总账到 87,989、阅读地图到 129,841、导航审计到 89,417、'
    '对账页到 8,424，五文件一笔落库（<code>3613ddb</code>）；建档 6,612（<code>5e85fe2</code>，'
    '字节与 sha1 双等）。</a></li>'
)

CARD423 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-423.md">'
    '<b>Round 423</b>\u3000将 R421、R422 两轮欠下的索引与站点两笔补齐、末者建档：索引两页到 '
    '227,061 与 206,215（<code>620b412</code>）、站点三页到 182,471 / 21,772 / 85,652'
    '（<code>74d96b4</code>），<code>map.html</code> 补第 417、418 行、<code>now.html</code> 四卡换 422–419；'
    '十六页合计 525,855 → 527,829；建档 6,412（<code>969f1fd</code>）。</a></li>'
)

SEG423 = (
    ' Round 423 将 R421、R422 两轮欠下的索引与站点两笔补齐、末者建档：索引两页到 227,061 与 206,215'
    '（<code>620b412</code>）、站点三页到 182,471 / 21,772 / 85,652（<code>74d96b4</code>），'
    '<code>map.html</code> 补第 417、418 行、<code>now.html</code> 四卡换 422–419；'
    '十六页合计 525,855 → 527,829；建档 6,412（<code>969f1fd</code>）。'
)

SEG424 = (
    ' Round 424 将五份描述型台账推到 R423 截面：核对单到 170,364（新起 <code>### Round 423</code> 章）、'
    '短链总账到 87,989、阅读地图到 129,841、导航审计到 89,417、对账页到 8,424（<code>3613ddb</code>）；'
    '建档 6,612（<code>5e85fe2</code>，字节与 sha1 双等）；十六页合计仍 527,829。'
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
    assert M[596] == "    </table>", repr(M[596])
    assert M[595].startswith("<tr><td>418</td>"), repr(M[595][:24])
    assert M[594].startswith("<tr><td>417</td>"), repr(M[594][:24])
    n_sub0 = raws["map.html"].count("<tr><td>")
    n_row0 = sum(1 for x in M if x.startswith("<tr><td>"))
    assert (n_sub0, n_row0) == (430, 306), (n_sub0, n_row0)

    mt = "\n".join(M[:596] + [R419, R420] + M[596:])
    assert mt.count("表已排到第 418 行") == 1
    mt = mt.replace("表已排到第 418 行", "表已排到第 420 行")
    old_chain = "第 418 行是 Round 422 补的，落点与一句话都取自"
    new_chain = ("第 418 行是 Round 422 补的，第 419 行是 Round 423 补的，"
                 "第 420 行是 Round 424 补的，落点与一句话都取自")
    assert mt.count(old_chain) == 1, mt.count(old_chain)
    mt = mt.replace(old_chain, new_chain)
    assert mt.count(R419) == 1 and mt.count(R420) == 1
    assert mt.count("<tr><td>") == 432
    assert sum(1 for x in mt.split("\n") if x.startswith("<tr><td>")) == 308

    # ---------- now.html ----------
    N = raws["now.html"].split("\n")
    assert N[110] == "    </ul>", repr(N[110])
    assert "round-422.md" in N[106] and "<b>Round 422</b>" in N[106]
    assert "round-421.md" in N[107] and "<b>Round 421</b>" in N[107]
    old_dash = N[95]
    for a, b in (
        ("round-422.md", "round-424.md"),
        ("共三百八十七份", "共三百八十九份"),
        ("二百六十七条、二十二万七千零六十一字节，已排到第 419 行",
         "二百六十九条、二十二万八千七百二十二字节，已排到第 421 行"),
    ):
        assert old_dash.count(a) == 1, (a, old_dash.count(a))
        old_dash = old_dash.replace(a, b)
    nt_lines = N[:106] + [CARD424, CARD423, N[106], N[107]] + N[110:]
    nt_lines[95] = old_dash
    assert sum(1 for x in nt_lines if '<li><a class="round"' in x) == 4, "卡片不是四张"
    order = [x[x.find("<b>Round "):x.find("</b>")] for x in nt_lines if '<li><a class="round"' in x]
    assert order == ["<b>Round 424", "<b>Round 423", "<b>Round 422", "<b>Round 421"], order
    nt = "\n".join(nt_lines)
    assert nt.count("    </ul>") == 3

    # ---------- index.html ----------
    I = raws["index.html"].split("\n")
    assert I[126].endswith("十六页合计仍 525,855。"), repr(I[126][-40:])
    assert I[128].count("round-422") == 2 and I[128].count("第 422 轮") == 1
    il = list(I)
    il[126] = il[126] + SEG423 + SEG424
    il[128] = il[128].replace("round-422", "round-424").replace("第 422 轮", "第 424 轮")
    it = "\n".join(il)
    assert it.count("Round 423") >= 1 and it.count("Round 424") >= 1

    outs = {"map.html": mt, "now.html": nt, "index.html": it}
    for name in outs:
        n0, n1 = sizes0[name], len(outs[name].encode())
        print("%s：%d → %d（%+d，元素 %d → %d）"
              % (name, n0, n1, n1 - n0, len(raws[name].split("\n")), len(outs[name].split("\n"))))
    print("map 行宽：R419 %d / R420 %d" % (len(R419.encode()), len(R420.encode())))
    print("now 卡宽：C424 %d / C423 %d（旧 318 / 381）"
          % (len(CARD424.encode()), len(CARD423.encode())))

    if dry:
        print("DRY：不落盘")
        return 0
    for f in (MAP, NOW, INDEX):
        f.write_text(outs[f.name], encoding="utf-8")
    print("已落盘")
    return 0


if __name__ == "__main__":
    sys.exit(main())
