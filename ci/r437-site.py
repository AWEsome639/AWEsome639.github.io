#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R437 站点笔：map 补第 431、432 两行并续链尾，now 四卡换 436–433、台账句推到 round-436，
index 的 Latest 续 R435、R436 两段并将轮次链接推到 436。

改前字节先取（sizes0），任何写操作之前。DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

NL = chr(10)

OLD_SIZES = {'map': 191065, 'now': 21824, 'index': 89970}
NEW_SIZES = {'map': 192502, 'now': 21796, 'index': 90669}
TOTAL0 = 540793
TOTAL1 = 542901

MAP_ANCHOR_OLD = '表已排到第 430 行，从 01 到现在一条不欠'
MAP_ANCHOR_NEW = '表已排到第 432 行，从 01 到现在一条不欠'

CHAIN_OLD = '第 430 行是 Round 434 补的，落点与一句话都取自各轮自己的档案'
CHAIN_NEW = '第 430 行是 Round 434 补的，第 431 行是 Round 435 补的，第 432 行是 Round 436 补的，落点与一句话都取自各轮自己的档案'

ROW431 = '<tr><td>431</td><td><code>docs/ci/r435-index.py</code>、<code>ci/r435-site.py</code>、<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/rounds/round-435.md</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>将索引与站点两笔同做、末者建档：索引两页到 237,450 与 213,132、份数句到三百九十六份，站点三页到 191,065 / 21,824 / 89,970（<code>149a4ab</code>），<code>map.html</code> 补第 429、430 行、<code>now.html</code> 四卡换 434–431；十六页合计 538,570 → 540,793；建档 6,969（<code>1cbbec6</code>）</td></tr>'

ROW432 = '<tr><td>432</td><td><code>docs/ci/r436-ledgers-a.py</code>、<code>docs/ci/r436-ledgers-b.py</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-436.md</code></td><td>将五份描述型台账对齐到 R435 截面：核对单到 189,981（新起 <code>### Round 435</code> 章）、短链总账到 91,707、阅读地图到 133,567、导航审计到 94,628、对账页到 8,862，五份合计 513,733 → 518,745（<code>9713065</code>、<code>440d8b9</code>）；建档 6,432（<code>3c8cf69</code>，sha1 <code>66473b0065</code>）</td></tr>'

CARD436 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-436.md"><b>Round 436</b>\u3000将五份描述型台账推到 R435 截面：核对单到 189,981（新起 <code>### Round 435</code> 章）、短链总账到 91,707、阅读地图到 133,567、导航审计到 94,628、对账页到 8,862，五份合计 513,733 → 518,745（<code>9713065</code>、<code>440d8b9</code>）；建档 6,432（<code>3c8cf69</code>）。</a></li>'

CARD435 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-435.md"><b>Round 435</b>\u3000将索引与站点两笔同做、末者建档：索引两页到 237,450 与 213,132（<code>93ed894</code>）、站点三页到 191,065 / 21,824 / 89,970（<code>149a4ab</code>），<code>map.html</code> 补第 429、430 行、<code>now.html</code> 四卡换 434–431；十六页合计 538,570 → 540,793；建档 6,969（<code>1cbbec6</code>）。</a></li>'

LEDGER_OLD = '现写到 <code>round-434.md</code>（R36 起共三百九十九份）'
LEDGER_NEW = '现写到 <code>round-436.md</code>（R36 起共四百零一份）'
TAIL_OLD = '（二百七十九条、二十三万七千四百五十字节，已排到第 431 行）'
TAIL_NEW = '（二百八十一条、二十三万九千一百四十一字节，已排到第 433 行）'

SEG435 = ' Round 435 将索引与站点两笔同做、末者建档：索引两页到 237,450 与 213,132（<code>93ed894</code>）、站点三页到 191,065 / 21,824 / 89,970（<code>149a4ab</code>），<code>map.html</code> 补第 429、430 行、<code>now.html</code> 四卡换 434–431；十六页合计 538,570 → 540,793；建档 6,969（<code>1cbbec6</code>）。'

SEG436 = ' Round 436 将五份描述型台账推到 R435 截面：核对单到 189,981（新起 <code>### Round 435</code> 章）、短链总账到 91,707、阅读地图到 133,567、导航审计到 94,628、对账页到 8,862（<code>9713065</code>、<code>440d8b9</code>）；建档 6,432（<code>3c8cf69</code>）；十六页合计仍 540,793。'


def edit_map():
    text = MAP.read_text()
    assert text.count(MAP_ANCHOR_OLD) == 1, text.count(MAP_ANCHOR_OLD)
    assert text.count(CHAIN_OLD) == 1, text.count(CHAIN_OLD)
    text = text.replace(MAP_ANCHOR_OLD, MAP_ANCHOR_NEW)
    text = text.replace(CHAIN_OLD, CHAIN_NEW)
    M = text.split(NL)
    assert M[607].startswith('<tr><td>430</td>'), M[607][:20]
    assert M[608] == '    </table>', repr(M[608])
    new = M[:608] + [ROW431, ROW432] + M[608:]
    MAP.write_text(NL.join(new))


def edit_now():
    text = NOW.read_text()
    assert text.count(LEDGER_OLD) == 1, text.count(LEDGER_OLD)
    assert text.count(TAIL_OLD) == 1, text.count(TAIL_OLD)
    text = text.replace(LEDGER_OLD, LEDGER_NEW).replace(TAIL_OLD, TAIL_NEW)
    N = text.split(NL)
    assert N[110] == '    </ul>', repr(N[110])
    assert N[106].find('round-434.md') > 0, N[106][:60]
    assert N[107].find('round-433.md') > 0, N[107][:60]
    assert N[108].find('round-432.md') > 0, N[108][:60]
    assert N[109].find('round-431.md') > 0, N[109][:60]
    new = N[:106] + [CARD436, CARD435, N[106], N[107]] + N[110:]
    NOW.write_text(NL.join(new))


def edit_index():
    text = IDX.read_text()
    I = text.split(NL)
    assert I[126].endswith('十六页合计仍 538,570。'), I[126][-30:]
    assert I[128].count('round-434') == 2, I[128].count('round-434')
    I[126] = I[126] + SEG435 + SEG436
    I[128] = I[128].replace('round-434', 'round-436').replace('第 434 轮', '第 436 轮')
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
