#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R435 站点笔：map 补第 429、430 两行并续链尾，now 四卡换 434–431、台账句推到 round-434，
index 的 Latest 续 R433、R434 两段并将轮次链接推到 434。

改前字节先取（sizes0），任何写操作之前。DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

NL = chr(10)

OLD_SIZES = {'map': 189600, 'now': 21793, 'index': 89243}
NEW_SIZES = {'map': 191065, 'now': 21824, 'index': 89970}
TOTAL0 = 538570
TOTAL1 = 540793

MAP_ANCHOR_OLD = '表已排到第 428 行，从 01 到现在一条不欠'
MAP_ANCHOR_NEW = '表已排到第 430 行，从 01 到现在一条不欠'

CHAIN_OLD = '第 428 行是 Round 432 补的，落点与一句话都取自各轮自己的档案'
CHAIN_NEW = ('第 428 行是 Round 432 补的，第 429 行是 Round 433 补的，'
             '第 430 行是 Round 434 补的，落点与一句话都取自各轮自己的档案')

ROW429 = (
    '<tr><td>429</td><td><code>docs/ci/r433-index.py</code>、<code>ci/r433-site.py</code>、'
    '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/rounds/round-433.md</code>、<code>map.html</code>、<code>now.html</code>、'
    '<code>index.html</code></td><td>将 R431、R432 两轮欠下的索引与站点两笔补齐、末者建档：'
    '索引两页到 235,716 与 212,025、份数句到三百九十四份，站点三页到 '
    '189,600 / 21,793 / 89,243（<code>509d0cb</code>），<code>map.html</code> 补第 429、430 行、'
    '<code>now.html</code> 四卡换 432–429；十六页合计 536,282 → 538,570；建档 7,004'
    '（<code>0927523</code>）</td></tr>'
)

ROW430 = (
    '<tr><td>430</td><td><code>docs/ci/r434-ledgers-a.py</code>、'
    '<code>docs/ci/r434-ledgers-b.py</code>、<code>docs/publish-checks.md</code>、'
    '<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
    '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、'
    '<code>docs/rounds/round-434.md</code></td><td>将五份描述型台账对齐到 R433 截面：核对单到 186,938'
    '（新起 <code>### Round 433</code> 章）、短链总账到 91,092、阅读地图到 132,971、'
    '导航审计到 93,943、对账页到 8,789，五份合计 508,510 → 513,733'
    '（<code>ed1a1b7</code>、<code>32cf6ee</code>）；建档 6,924（<code>e5150e0</code>，'
    'sha1 <code>55d228b3af</code>）</td></tr>'
)

CARD434 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
    'round-434.md"><b>Round 434</b>\u3000将五份描述型台账推到 R433 截面：核对单到 186,938'
    '（新起 <code>### Round 433</code> 章）、短链总账到 91,092、阅读地图到 132,971、'
    '导航审计到 93,943、对账页到 8,789，五份合计 508,510 → 513,733（<code>ed1a1b7</code>、'
    '<code>32cf6ee</code>）；建档 6,924（<code>e5150e0</code>）。</a></li>'
)

CARD433 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
    'round-433.md"><b>Round 433</b>\u3000将 R431、R432 两轮欠下的索引与站点两笔补齐、末者建档：'
    '索引两页到 235,716 与 212,025（<code>72fe243</code>）、站点三页到 189,600 / 21,793 / 89,243'
    '（<code>509d0cb</code>），<code>map.html</code> 补第 429、430 行、<code>now.html</code> 四卡换 '
    '432–429；十六页合计 536,282 → 538,570；建档 7,004（<code>0927523</code>）。</a></li>'
)

LEDGER_OLD = '现写到 <code>round-432.md</code>（R36 起共三百九十七份）'
LEDGER_NEW = '现写到 <code>round-434.md</code>（R36 起共三百九十九份）'
TAIL_OLD = '（二百七十七条、二十三万五千七百一十六字节，已排到第 429 行）'
TAIL_NEW = '（二百七十九条、二十三万七千四百五十字节，已排到第 431 行）'

SEG433 = (
    ' Round 433 将 R431、R432 两轮欠下的索引与站点两笔补齐、末者建档：索引两页到 235,716 与 '
    '212,025（<code>72fe243</code>）、站点三页到 189,600 / 21,793 / 89,243（<code>509d0cb</code>），'
    '<code>map.html</code> 补第 429、430 行、<code>now.html</code> 四卡换 432–429；'
    '十六页合计 536,282 → 538,570；建档 7,004（<code>0927523</code>）。'
)

SEG434 = (
    ' Round 434 将五份描述型台账推到 R433 截面：核对单到 186,938（新起 <code>### Round 433</code> 章）、'
    '短链总账到 91,092、阅读地图到 132,971、导航审计到 93,943、对账页到 8,789'
    '（<code>ed1a1b7</code>、<code>32cf6ee</code>）；建档 6,924（<code>e5150e0</code>）；'
    '十六页合计仍 538,570。'
)


def edit_map():
    text = MAP.read_text()
    assert text.count(MAP_ANCHOR_OLD) == 1, text.count(MAP_ANCHOR_OLD)
    assert text.count(CHAIN_OLD) == 1, text.count(CHAIN_OLD)
    text = text.replace(MAP_ANCHOR_OLD, MAP_ANCHOR_NEW)
    text = text.replace(CHAIN_OLD, CHAIN_NEW)
    M = text.split(NL)
    assert M[605].startswith('<tr><td>428</td>'), M[605][:20]
    assert M[606] == '    </table>', repr(M[606])
    new = M[:606] + [ROW429, ROW430] + M[606:]
    MAP.write_text(NL.join(new))


def edit_now():
    text = NOW.read_text()
    assert text.count(LEDGER_OLD) == 1, text.count(LEDGER_OLD)
    assert text.count(TAIL_OLD) == 1, text.count(TAIL_OLD)
    text = text.replace(LEDGER_OLD, LEDGER_NEW).replace(TAIL_OLD, TAIL_NEW)
    N = text.split(NL)
    assert N[110] == '    </ul>', repr(N[110])
    assert N[106].find('round-432.md') > 0, N[106][:60]
    assert N[107].find('round-431.md') > 0, N[107][:60]
    assert N[108].find('round-430.md') > 0, N[108][:60]
    assert N[109].find('round-429.md') > 0, N[109][:60]
    new = N[:106] + [CARD434, CARD433, N[106], N[107]] + N[110:]
    NOW.write_text(NL.join(new))


def edit_index():
    text = IDX.read_text()
    I = text.split(NL)
    assert I[126].endswith('十六页合计仍 536,282。'), I[126][-30:]
    assert I[128].count('round-432') == 2, I[128].count('round-432')
    I[126] = I[126] + SEG433 + SEG434
    I[128] = I[128].replace('round-432', 'round-434').replace('第 432 轮', '第 434 轮')
    IDX.write_text(NL.join(I))


def main():
    dry = os.environ.get('DRY') == '1'
    sizes0 = {}
    for name, path in (('map', MAP), ('now', NOW), ('index', IDX)):
        sizes0[name] = len(path.read_bytes())
    print('in', sizes0)
    for k in sizes0:
        assert sizes0[k] == OLD_SIZES[k], (k, sizes0[k], OLD_SIZES[k])
    edit_map()
    edit_now()
    edit_index()
    sizes1 = {}
    for name, path in (('map', MAP), ('now', NOW), ('index', IDX)):
        sizes1[name] = len(path.read_bytes())
    total1 = TOTAL0 + sum(sizes1[k] - sizes0[k] for k in sizes1)
    print('out', sizes1)
    print('delta', {k: sizes1[k] - sizes0[k] for k in sizes1})
    print('total', total1)
    if dry:
        return
    for k in sizes1:
        assert sizes1[k] == NEW_SIZES[k], (k, sizes1[k], NEW_SIZES[k])
    assert total1 == TOTAL1, (total1, TOTAL1)
    print('ok')


if __name__ == '__main__':
    main()
