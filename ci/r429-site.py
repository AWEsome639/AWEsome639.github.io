#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R429 站点笔：map 补第 423、424 两行并续链尾；now 四卡换 428–425、台账句推到
round-428.md／三百九十三份／二百七十三条／232,091 字节／第 425 行；index 的 Latest
续 R427、R428 两段、末行改指 round-428。

改前长度一律在任何写操作之前取。DRY=1 只打印不落盘。
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "map.html"
NOW = ROOT / "now.html"
INDEX = ROOT / "index.html"

EXPECT = {"map.html": 185241, "now.html": 21801, "index.html": 87108}

R423 = (
    '<tr><td>423</td><td><code>docs/ci/r427-index.py</code>、<code>ci/r427-site.py</code>、'
    '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/rounds/round-427.md</code>、<code>map.html</code>、<code>now.html</code>、'
    '<code>index.html</code></td><td>将 R425、R426 两轮欠下的索引与站点两笔补齐、末者建档：'
    '索引两页到 230,380 与 208,518（<code>c9e515c</code>）、站点三页到 185,241 / 21,801 / 87,108'
    '（<code>7cb8e92</code>），<code>map.html</code> 补第 421、422 行、<code>now.html</code> 四卡换 426–423；'
    '十六页合计 529,961 → 532,084；建档 8,116（<code>13fff0d</code>）</td></tr>'
)

R424 = (
    '<tr><td>424</td><td><code>docs/ci/r428-ledgers.py</code>、<code>docs/publish-checks.md</code>、'
    '<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
    '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、'
    '<code>docs/rounds/round-428.md</code></td><td>将五份描述型台账对齐到 R427 截面：'
    '核对单到 176,555（新起 <code>### Round 427</code> 章）、短链总账到 89,213、'
    '阅读地图到 131,189、导航审计到 91,549、对账页到 8,570，五份合计 491,562 → 497,076'
    '（<code>c97ee69</code>）；建档 6,486（<code>8b8f70d</code>，字节相等、sha1 经订正）</td></tr>'
)

CARD428 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-428.md">'
    '<b>Round 428</b>\u3000将五份描述型台账推到 R427 截面：核对单到 176,555（新起 '
    '<code>### Round 427</code> 章）、短链总账到 89,213、阅读地图到 131,189、导航审计到 91,549、'
    '对账页到 8,570，五文件一笔落库（<code>c97ee69</code>）；建档 6,486（<code>8b8f70d</code>，'
    '字节相等、sha1 经「把→将」订正）。</a></li>'
)

CARD427 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-427.md">'
    '<b>Round 427</b>\u3000将 R425、R426 两轮欠下的索引与站点两笔补齐、末者建档：索引两页到 '
    '230,380 与 208,518（<code>c9e515c</code>）、站点三页到 185,241 / 21,801 / 87,108'
    '（<code>7cb8e92</code>），<code>map.html</code> 补第 421、422 行、<code>now.html</code> 四卡换 426–423；'
    '十六页合计 529,961 → 532,084；建档 8,116（<code>13fff0d</code>）。</a></li>'
)

SEG427 = (
    ' Round 427 将 R425、R426 两轮欠下的索引与站点两笔补齐、末者建档：索引两页到 230,380 与 208,518'
    '（<code>c9e515c</code>）、站点三页到 185,241 / 21,801 / 87,108（<code>7cb8e92</code>），'
    '<code>map.html</code> 补第 421、422 行、<code>now.html</code> 四卡换 426–423；'
    '十六页合计 529,961 → 532,084；建档 8,116（<code>13fff0d</code>）。'
)

SEG428 = (
    ' Round 428 将五份描述型台账推到 R427 截面：核对单到 176,555（新起 <code>### Round 427</code> 章）、'
    '短链总账到 89,213、阅读地图到 131,189、导航审计到 91,549、对账页到 8,570（<code>c97ee69</code>）；'
    '建档 6,486（<code>8b8f70d</code>）；十六页合计仍 532,084。'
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
    assert M[600] == "    </table>", repr(M[600])
    assert M[599].startswith("<tr><td>422</td>"), repr(M[599][:24])
    assert M[598].startswith("<tr><td>421</td>"), repr(M[598][:24])
    n_sub0 = raws["map.html"].count("<tr><td>")
    n_row0 = sum(1 for x in M if x.startswith("<tr><td>"))
    assert (n_sub0, n_row0) == (434, 310), (n_sub0, n_row0)

    mt = "\n".join(M[:600] + [R423, R424] + M[600:])
    assert mt.count("表已排到第 422 行") == 1
    mt = mt.replace("表已排到第 422 行", "表已排到第 424 行")
    old_chain = "第 422 行是 Round 426 补的，落点与一句话都取自"
    new_chain = ("第 422 行是 Round 426 补的，第 423 行是 Round 427 补的，"
                 "第 424 行是 Round 428 补的，落点与一句话都取自")
    assert mt.count(old_chain) == 1, mt.count(old_chain)
    mt = mt.replace(old_chain, new_chain)
    assert mt.count(R423) == 1 and mt.count(R424) == 1
    assert mt.count("<tr><td>") == 436
    assert sum(1 for x in mt.split("\n") if x.startswith("<tr><td>")) == 312

    # ---------- now.html ----------
    N = raws["now.html"].split("\n")
    assert N[110] == "    </ul>", repr(N[110])
    assert "round-426.md" in N[106] and "<b>Round 426</b>" in N[106]
    assert "round-425.md" in N[107] and "<b>Round 425</b>" in N[107]
    old_dash = N[95]
    for a, b in (
        ("round-426.md", "round-428.md"),
        ("共三百九十一份", "共三百九十三份"),
        ("二百七十一条、二十三万零三百八十字节，已排到第 423 行",
         "二百七十三条、二十三万二千零九十一字节，已排到第 425 行"),
    ):
        assert old_dash.count(a) == 1, (a, old_dash.count(a))
        old_dash = old_dash.replace(a, b)
    nt_lines = N[:106] + [CARD428, CARD427, N[106], N[107]] + N[110:]
    nt_lines[95] = old_dash
    assert sum(1 for x in nt_lines if '<li><a class="round"' in x) == 4, "卡片不是四张"
    order = [x[x.find("<b>Round "):x.find("</b>")] for x in nt_lines if '<li><a class="round"' in x]
    assert order == ["<b>Round 428", "<b>Round 427", "<b>Round 426", "<b>Round 425"], order
    nt = "\n".join(nt_lines)
    assert nt.count("    </ul>") == 3

    # ---------- index.html ----------
    I = raws["index.html"].split("\n")
    assert I[126].endswith("十六页合计仍 529,961。"), repr(I[126][-40:])
    assert I[128].count("round-426") == 2 and I[128].count("第 426 轮") == 1
    il = list(I)
    il[126] = il[126] + SEG427 + SEG428
    il[128] = il[128].replace("round-426", "round-428").replace("第 426 轮", "第 428 轮")
    it = "\n".join(il)
    assert it.count("Round 427") >= 1 and it.count("Round 428") >= 1

    outs = {"map.html": mt, "now.html": nt, "index.html": it}
    for name in outs:
        n0, n1 = sizes0[name], len(outs[name].encode())
        print("%s：%d → %d（%+d，元素 %d → %d）"
              % (name, n0, n1, n1 - n0, len(raws[name].split("\n")), len(outs[name].split("\n"))))
    print("map 行宽：R423 %d / R424 %d" % (len(R423.encode()), len(R424.encode())))
    print("now 卡宽：C428 %d / C427 %d（旧 455 / 510）"
          % (len(CARD428.encode()), len(CARD427.encode())))

    if dry:
        print("DRY：不落盘")
        return 0
    for f in (MAP, NOW, INDEX):
        f.write_text(outs[f.name], encoding="utf-8")
    print("已落盘")
    return 0


if __name__ == "__main__":
    sys.exit(main())
