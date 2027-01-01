import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "map.html"
NOW = ROOT / "now.html"
IDX = ROOT / "index.html"

SB = '\u3000'

ROW = "<tr><td>323</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-323.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 322 行、补记页到 122,777、主索引 131,949、份数句到二百八十八份；站点三页一笔到 106,476 / 21,801 / 41,636，Now 四卡换 322–319、台账句到一百七十三条、十二万二千七百七十七字节；四份描述型台账分两支收口到十六页合计 407,913；建档 2,702；两段表后句连着第四轮一起推（323 与 322），差一轮的缺口照旧挂着</td></tr>"

CARD = "<li><a class=\"round\" href=\"https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-323.md\"><b>Round 323</b>" + SB + "索引两页接上第 322 行、份数句到二百八十八份（<code>1c54109</code>）；站点三页一笔到 106,476 / 21,801 / 41,636（<code>984a260</code>）；四份描述型台账分两支收口到 407,913（<code>55da730</code> / <code>56bd4d4</code>）；建档 2,702（<code>4fa8efa</code>）；两段表后句连着第四轮一起推。</li>"

GONE = "https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-319.md"

ADD = " Round 323 五笔数据，次序照旧：索引两页到 122,777 / 131,949（<code>1c54109</code>）；站点三页一笔到 106,476 / 21,801 / 41,636（<code>984a260</code>），map 补上第 322 行、两段表后句一起推到 322 与 321，now 连着七轮里有六轮往短里走、这一轮终于是长的；四份描述型台账分两支收口到 407,913（<code>55da730</code> / <code>56bd4d4</code>），建档 2,702（<code>4fa8efa</code>）。另记：本机载荷带着三段分区注释推上去被省掉，`diff` 报三处差异却全是注释行、行为一字不差；注释少了之后每段行号都挪，hunk 头也一并错位，比对时先看差异是不是注释。"


def main():
    sm = MAP.read_text()
    T = sm.split("\n")
    assert len(sm.encode()) == 106476
    i = None
    for k, l in enumerate(T):
        if l.startswith("<tr><td>322</td>"):
            assert i is None
            i = k
    assert i is not None
    assert T[i + 1] == "    </table>"
    T.insert(i + 1, ROW)

    a = '第 322 行是 Round 323 补的，'
    b = '第 321 行是 Round 322 补的，'
    n1 = n2 = 0
    for k, l in enumerate(T):
        if l.lstrip().startswith('<p style="margin-top:14px">') and '表已排到第' in l:
            if l.startswith('    <p style="margin-top:14px">表已排到第 322 行'):
                assert a in l and l.count(a) == 1
                assert l.count('第 323 行是 Round 324 补的') == 0
                T[k] = l.replace('表已排到第 322 行', '表已排到第 323 行', 1)
                T[k] = T[k].replace(a, a + '第 323 行是 Round 324 补的，', 1)
                n1 += 1
            elif l.startswith('    <p style="margin-top:14px">表已排到第 321 行'):
                assert b in l and l.count(b) == 1
                T[k] = l.replace('表已排到第 321 行', '表已排到第 322 行', 1)
                T[k] = T[k].replace(b, b + '第 322 行是 Round 323 补的，', 1)
                n2 += 1
    assert n1 == 1 and n2 == 1, (n1, n2)
    assert sm.count("<table") == sm.count("</table>") == 4
    om = "\n".join(T)
    assert om.count("<table") == om.count("</table>") == 4
    assert om.endswith("\n")
    print("map", 106476, "->", len(om.encode()))
    if not os.environ.get("DRY"):
        MAP.write_text(om)

    sn = NOW.read_text()
    N = sn.split("\n")
    assert len(sn.encode()) == 21801
    k = None
    for idx, l in enumerate(N):
        if '<li><b>台账</b><span>' in l:
            assert l.startswith('      <li><b>台账</b><span>')
            k = idx
    assert k is not None and len(N[k]) == 215
    old = N[k]
    N[k] = old.replace('round-322.md', 'round-323.md', 1)
    N[k] = N[k].replace('共二百八十七份', '共二百八十八份', 1)
    N[k] = N[k].replace('一百七十三条、十二万二千七百七十七字节，已排到第 322 行', '一百七十四条、十二万四千一百二十二字节，已排到第 323 行', 1)
    assert 'round-323.md' in N[k] and '二百八十八份' in N[k] and '一百七十四条' in N[k]
    assert '十二万四千一百二十二字节' in N[k] and '已排到第 323 行' in N[k]

    cards = []
    for idx, l in enumerate(N):
        if l.startswith('<li><a class="round" href="') and 'class="round" href' in l:
            cards.append(idx)
    assert len(cards) == 4, cards
    assert N[cards[0]].split('rounds/')[1][:9] == 'round-322'
    N.insert(cards[0], CARD)
    gone = [idx2 for idx2, l in enumerate(N) if GONE in l]
    assert len(gone) == 1, gone
    del N[gone[0]]
    cards2 = [l for l in N if l.startswith('<li><a class="round" href="')]
    assert len(cards2) == 4, len(cards2)
    assert [x.split('rounds/')[1][:9] for x in cards2] == ['round-323', 'round-322', 'round-321', 'round-320']
    on = "\n".join(N)
    assert on.endswith("\n")
    print("now", 21801, "->", len(on.encode()))
    if not os.environ.get("DRY"):
        NOW.write_text(on)

    si = IDX.read_text()
    I = si.split("\n")
    assert len(si.encode()) == 41636
    assert I[126].startswith('    <b>Latest:</b> ')
    assert I[126].endswith('改之前得先问是哪一个。')
    assert si.count('改之前得先问是哪一个。') == 1
    I[126] = I[126] + ADD
    assert si.count('round-322.md') == 1
    assert I[128].count('322') == 3
    I[128] = '    分轮记录见第 323 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-323.md">round-323</a>。'
    oi = "\n".join(I)
    assert oi.endswith("\n")
    print("index", 41636, "->", len(oi.encode()))
    if not os.environ.get("DRY"):
        IDX.write_text(oi)


main()
