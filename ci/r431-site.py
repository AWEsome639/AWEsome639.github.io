#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R431 站点笔：map 补第 425、426 两行并续链尾；now 四卡换 430–427、台账句推到
round-430.md／三百九十五份／二百七十五条／233,745 字节／第 427 行；index 的 Latest
续 R429、R430 两段、末行改指 round-430。

改前长度一律在任何写操作之前取。DRY=1 只打印不落盘。
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
INDEX = ROOT / 'index.html'

EXPECT = {'map.html': 186634, 'now.html': 21827, 'index.html': 87812}

NL = chr(10)

R425 = (
    '<tr><td>425</td><td><code>docs/ci/r429-index.py</code>、<code>ci/r429-site.py</code>、'
    '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/rounds/round-429.md</code>、<code>map.html</code>、<code>now.html</code>、'
    '<code>index.html</code></td><td>将 R427、R428 两轮欠下的索引与站点两笔补齐、末者建档：'
    '索引两页到 232,091 与 209,691（<code>4d1cfe3</code>）、站点三页到 186,634 / 21,827 / 87,812'
    '（<code>3e1df9e</code>），<code>map.html</code> 补第 423、424 行、<code>now.html</code> 四卡换 428–425；'
    '十六页合计 532,084 → 534,207；建档 8,157（<code>752b6a2</code>）</td></tr>'
)

R426 = (
    '<tr><td>426</td><td><code>docs/ci/r430-ledgers.py</code>、<code>docs/publish-checks.md</code>、'
    '<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
    '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、'
    '<code>docs/rounds/round-430.md</code></td><td>将五份描述型台账对齐到 R429 截面：'
    '核对单到 180,034（新起 <code>### Round 429</code> 章）、短链总账到 89,825、'
    '阅读地图到 131,748、导航审计到 92,571、对账页到 8,643，五份合计 497,076 → 502,821'
    '（<code>eec3461</code>）；建档 7,004（<code>adec7b3</code>，sha1 <code>f7f6240488</code>）</td></tr>'
)

CARD430 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-430.md">'
    '<b>Round 430</b>\u3000将五份描述型台账推到 R429 截面：核对单到 180,034（新起 '
    '<code>### Round 429</code> 章）、短链总账到 89,825、阅读地图到 131,748、导航审计到 92,571、'
    '对账页到 8,643，五文件一笔落库（<code>eec3461</code>）；建档 7,004（<code>adec7b3</code>）。</a></li>'
)

CARD429 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-429.md">'
    '<b>Round 429</b>\u3000将 R427、R428 两轮欠下的索引与站点两笔补齐、末者建档：索引两页到 '
    '232,091 与 209,691（<code>4d1cfe3</code>）、站点三页到 186,634 / 21,827 / 87,812'
    '（<code>3e1df9e</code>），<code>map.html</code> 补第 423、424 行、<code>now.html</code> 四卡换 428–425；'
    '十六页合计 532,084 → 534,207；建档 8,157（<code>752b6a2</code>）。</a></li>'
)

SEG429 = (
    ' Round 429 将 R427、R428 两轮欠下的索引与站点两笔补齐、末者建档：索引两页到 232,091 与 209,691'
    '（<code>4d1cfe3</code>）、站点三页到 186,634 / 21,827 / 87,812（<code>3e1df9e</code>），'
    '<code>map.html</code> 补第 423、424 行、<code>now.html</code> 四卡换 428–425；'
    '十六页合计 532,084 → 534,207；建档 8,157（<code>752b6a2</code>）。'
)

SEG430 = (
    ' Round 430 将五份描述型台账推到 R429 截面：核对单到 180,034（新起 <code>### Round 429</code> 章）、'
    '短链总账到 89,825、阅读地图到 131,748、导航审计到 92,571、对账页到 8,643（<code>eec3461</code>）；'
    '建档 7,004（<code>adec7b3</code>）；十六页合计仍 534,207。'
)


def main() -> int:
    dry = os.environ.get('DRY') == '1'
    sizes0 = {}
    raws = {}
    for f in (MAP, NOW, INDEX):
        raws[f.name] = f.read_text(encoding='utf-8')
        sizes0[f.name] = len(raws[f.name].encode())

    print('改前：map %d / now %d / index %d'
          % (sizes0['map.html'], sizes0['now.html'], sizes0['index.html']))
    for k, v in EXPECT.items():
        assert sizes0[k] == v, '%s 改前字节不是 %d' % (k, v)

    # ---------- map.html ----------
    M = raws['map.html'].split(NL)
    assert len(M) == 682, len(M)
    assert M[602] == '    </table>', repr(M[602])
    assert M[600].startswith('<tr><td>423</td>'), repr(M[600][:24])
    assert M[601].startswith('<tr><td>424</td>'), repr(M[601][:24])
    n_sub0 = raws['map.html'].count('<tr><td>')
    n_row0 = sum(1 for x in M if x.startswith('<tr><td>'))
    assert (n_sub0, n_row0) == (436, 312), (n_sub0, n_row0)

    mt = NL.join(M[:602] + [R425, R426] + M[602:])
    assert mt.count('表已排到第 424 行') == 1
    mt = mt.replace('表已排到第 424 行', '表已排到第 426 行')
    old_chain = '第 424 行是 Round 428 补的，落点与一句话都取自'
    new_chain = ('第 424 行是 Round 428 补的，第 425 行是 Round 429 补的，'
                 '第 426 行是 Round 430 补的，落点与一句话都取自')
    assert mt.count(old_chain) == 1, mt.count(old_chain)
    mt = mt.replace(old_chain, new_chain)
    assert mt.count(R425) == 1 and mt.count(R426) == 1
    assert mt.count('<tr><td>') == 438
    assert sum(1 for x in mt.split(NL) if x.startswith('<tr><td>')) == 314

    # ---------- now.html ----------
    N = raws['now.html'].split(NL)
    assert len(N) == 227, len(N)
    assert N[110] == '    </ul>', repr(N[110])
    assert 'round-428.md' in N[106] and '<b>Round 428</b>' in N[106]
    assert 'round-427.md' in N[107] and '<b>Round 427</b>' in N[107]
    old_dash = N[95]
    for a, b in (
        ('round-428.md', 'round-430.md'),
        ('共三百九十三份', '共三百九十五份'),
        ('二百七十三条、二十三万二千零九十一字节，已排到第 425 行',
         '二百七十五条、二百三十三万三千七百四十五字节，已排到第 427 行'),
    ):
        assert old_dash.count(a) == 1, (a, old_dash.count(a))
        old_dash = old_dash.replace(a, b)
    nt_lines = N[:106] + [CARD430, CARD429, N[106], N[107]] + N[110:]
    nt_lines[95] = old_dash
    assert sum(1 for x in nt_lines if '<li><a class="round"' in x) == 4, '卡片不是四张'
    order = [x[x.find('<b>Round '):x.find('</b>')] for x in nt_lines if '<li><a class="round"' in x]
    assert order == ['<b>Round 430', '<b>Round 429', '<b>Round 428', '<b>Round 427'], order
    nt = NL.join(nt_lines)
    assert nt.count('    </ul>') == 3

    # ---------- index.html ----------
    I = raws['index.html'].split(NL)
    assert len(I) == 328, len(I)
    assert I[126].endswith('十六页合计仍 532,084。'), repr(I[126][-40:])
    assert I[128].count('round-428') == 2 and I[128].count('第 428 轮') == 1
    il = list(I)
    il[126] = il[126] + SEG429 + SEG430
    il[128] = il[128].replace('round-428', 'round-430').replace('第 428 轮', '第 430 轮')
    it = NL.join(il)
    assert it.count('Round 429') >= 1 and it.count('Round 430') >= 1
    assert it.count('第 430 轮') == 1

    outs = {'map.html': mt, 'now.html': nt, 'index.html': it}
    for name in outs:
        n0, n1 = sizes0[name], len(outs[name].encode())
        print('%s：%d → %d（%+d，元素 %d → %d）'
              % (name, n0, n1, n1 - n0, len(raws[name].split(NL)), len(outs[name].split(NL))))
    print('map 行宽：R425 %d / R426 %d' % (len(R425.encode()), len(R426.encode())))
    print('now 卡宽：C430 %d / C429 %d（进旧 478 / 510，退 455 / 510）'
          % (len(CARD430.encode()), len(CARD429.encode())))
    print('index 段宽：SEG429 %d / SEG430 %d' % (len(SEG429.encode()), len(SEG430.encode())))

    if dry:
        print('DRY：不落盘')
        return 0
    for f in (MAP, NOW, INDEX):
        f.write_text(outs[f.name], encoding='utf-8')
    print('已落盘')
    return 0


if __name__ == '__main__':
    sys.exit(main())
