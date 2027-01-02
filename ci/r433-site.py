#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R433 站点笔：map 补第 427、428 两行并续链尾，now 四卡换 432–429、台账句推到 round-432，
index 的 Latest 续 R431、R432 两段并把轮次链接推到 432。

改前字节先取（sizes0），任何写操作之前。DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

NL = chr(10)

OLD_SIZES = {'map': 188026, 'now': 21806, 'index': 88516}
NEW_SIZES = {'map': 189600, 'now': 21793, 'index': 89243}
TOTAL0 = 536282
TOTAL1 = 538570

MAP_ANCHOR_OLD = '表已排到第 426 行，从 01 到现在一条不欠'
MAP_ANCHOR_NEW = '表已排到第 428 行，从 01 到现在一条不欠'

CHAIN_OLD = '第 426 行是 Round 430 补的，落点与一句话都取自各轮自己的档案'
CHAIN_NEW = ('第 426 行是 Round 430 补的，第 427 行是 Round 431 补的，'
             '第 428 行是 Round 432 补的，落点与一句话都取自各轮自己的档案')

ROW427 = (
    '<tr><td>427</td><td><code>docs/ci/r431-index.py</code>、<code>ci/r431-site.py</code>、'
    '<code>ci/r431b-site.py</code>、<code>docs/rounds/index-tail.md</code>、'
    '<code>docs/rounds/README.md</code>、<code>docs/rounds/round-431.md</code>、<code>map.html</code>、'
    '<code>now.html</code>、<code>index.html</code></td><td>将 R429、R430 两轮欠下的索引与站点两笔补齐、'
    '末者建档：索引两页到 233,745 与 210,840、份数句到三百九十二份，站点三页到 '
    '188,026 / 21,806 / 88,516（<code>6aa95b3</code>），<code>map.html</code> 补第 425、426 行、'
    '<code>now.html</code> 四卡换 430–427；十六页合计 534,207 → 536,282；建档 9,509'
    '（<code>84f5ee7</code>，<code>now.html</code> 台账句多一枚「百」经订正笔拉回 21,806）</td></tr>'
)

ROW428 = (
    '<tr><td>428</td><td><code>docs/ci/r432-ledgers-a.py</code>、'
    '<code>docs/ci/r432-ledgers-b.py</code>、<code>docs/publish-checks.md</code>、'
    '<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
    '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、'
    '<code>docs/rounds/round-432.md</code></td><td>将五份描述型台账对齐到 R431 截面：核对单到 183,694'
    '（新起 <code>### Round 431</code> 章）、短链总账到 90,456、阅读地图到 132,389、'
    '导航审计到 93,255、对账页到 8,716，五份合计 502,821 → 508,510'
    '（<code>406b17c</code>、<code>a46b649</code>）；建档 9,742（<code>543e2fd</code>，'
    'sha1 <code>b5647e8f01</code>）</td></tr>'
)

CARD432 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
    'round-432.md"><b>Round 432</b>\u3000将五份描述型台账推到 R431 截面：核对单到 183,694'
    '（新起 <code>### Round 431</code> 章）、短链总账到 90,456、阅读地图到 132,389、'
    '导航审计到 93,255、对账页到 8,716，五份合计 502,821 → 508,510（<code>406b17c</code>、'
    '<code>a46b649</code>）；建档 9,742（<code>543e2fd</code>）。</a></li>'
)

CARD431 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
    'round-431.md"><b>Round 431</b>\u3000将 R429、R430 两轮欠下的索引与站点两笔补齐、末者建档：'
    '索引两页到 233,745 与 210,840（<code>77b02d5</code>）、站点三页到 188,026 / 21,806 / 88,516'
    '（<code>6aa95b3</code>），<code>map.html</code> 补第 425、426 行、<code>now.html</code> 四卡换 '
    '430–427；十六页合计 534,207 → 536,282；建档 9,509（<code>84f5ee7</code>）。</a></li>'
)

LEDGER_OLD = '现写到 <code>round-430.md</code>（R36 起共三百九十五份）'
LEDGER_NEW = '现写到 <code>round-432.md</code>（R36 起共三百九十七份）'
TAIL_OLD = '（二百七十五条、二十三万三千七百四十五字节，已排到第 427 行）'
TAIL_NEW = '（二百七十七条、二十三万五千七百一十六字节，已排到第 429 行）'

SEG431 = (
    ' Round 431 将 R429、R430 两轮欠下的索引与站点两笔补齐、末者建档：索引两页到 233,745 与 '
    '210,840（<code>77b02d5</code>）、站点三页到 188,026 / 21,806 / 88,516（<code>6aa95b3</code>），'
    '<code>map.html</code> 补第 425、426 行、<code>now.html</code> 四卡换 430–427；'
    '十六页合计 534,207 → 536,282；建档 9,509（<code>84f5ee7</code>）。'
)

SEG432 = (
    ' Round 432 将五份描述型台账推到 R431 截面：核对单到 183,694（新起 <code>### Round 431</code> 章）、'
    '短链总账到 90,456、阅读地图到 132,389、导航审计到 93,255、对账页到 8,716'
    '（<code>406b17c</code>、<code>a46b649</code>）；建档 9,742（<code>543e2fd</code>）；'
    '十六页合计仍 536,282。'
)


def edit_map():
    text = MAP.read_text()
    assert text.count(MAP_ANCHOR_OLD) == 1, text.count(MAP_ANCHOR_OLD)
    assert text.count(CHAIN_OLD) == 1, text.count(CHAIN_OLD)
    text = text.replace(MAP_ANCHOR_OLD, MAP_ANCHOR_NEW)
    text = text.replace(CHAIN_OLD, CHAIN_NEW)
    M = text.split(NL)
    assert M[603].startswith('<tr><td>426</td>'), M[603][:20]
    assert M[604] == '    </table>', repr(M[604])
    new = M[:604] + [ROW427, ROW428] + M[604:]
    MAP.write_text(NL.join(new))


def edit_now():
    text = NOW.read_text()
    assert text.count(LEDGER_OLD) == 1, text.count(LEDGER_OLD)
    assert text.count(TAIL_OLD) == 1, text.count(TAIL_OLD)
    text = text.replace(LEDGER_OLD, LEDGER_NEW).replace(TAIL_OLD, TAIL_NEW)
    N = text.split(NL)
    assert N[110] == '    </ul>', repr(N[110])
    assert N[106].find('round-430.md') > 0, N[106][:60]
    assert N[107].find('round-429.md') > 0, N[107][:60]
    assert N[108].find('round-428.md') > 0, N[108][:60]
    assert N[109].find('round-427.md') > 0, N[109][:60]
    new = N[:106] + [CARD432, CARD431, N[106], N[107]] + N[110:]
    NOW.write_text(NL.join(new))


def edit_index():
    text = IDX.read_text()
    I = text.split(NL)
    assert I[126].endswith('十六页合计仍 534,207。'), I[126][-30:]
    assert I[128].count('round-430') == 2, I[128].count('round-430')
    I[126] = I[126] + SEG431 + SEG432
    I[128] = I[128].replace('round-430', 'round-432').replace('第 430 轮', '第 432 轮')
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
