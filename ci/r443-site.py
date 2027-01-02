#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R443 站点笔：map 补第 437、438 两行并续链尾，now 四卡换 442–439、台账句推到 round-442，
index 的 Latest 续 R441、R442 两段并将轮次链接推到 442。

改前字节先取（sizes0），任何写操作之前。DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

NL = chr(10)

OLD_SIZES = {'map': 195367, 'now': 21765, 'index': 92067}
NEW_SIZES = {'map': 196802, 'now': 21768, 'index': 92766}
TOTAL0 = 547133
TOTAL1 = 549270

MAP_ANCHOR_OLD = '表已排到第 436 行，从 01 到现在一条不欠'
MAP_ANCHOR_NEW = '表已排到第 438 行，从 01 到现在一条不欠'

CHAIN_OLD = '第 436 行是 Round 440 补的，落点与一句话都取自各轮自己的档案'
CHAIN_NEW = '第 436 行是 Round 440 补的，第 437 行是 Round 441 补的，第 438 行是 Round 442 补的，落点与一句话都取自各轮自己的档案'

ROW437 = '<tr><td>437</td><td><code>docs/ci/r441-index.py</code>、<code>ci/r441-site.py</code>、<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/rounds/round-441.md</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>将索引与站点两笔同做、末者建档：索引两页到 242,594 与 216,348、份数句到四百零二份，站点三页到 195,367 / 21,765 / 92,067（<code>c85f8be</code>），<code>map.html</code> 补第 435、436 行、<code>now.html</code> 四卡换 440–437；十六页合计 545,006 → 547,133；建档 5,838（<code>73439ca</code>）</td></tr>'

ROW438 = '<tr><td>438</td><td><code>docs/ci/r442-ledgers-a.py</code>、<code>docs/ci/r442-ledgers-b.py</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-442.md</code></td><td>将五份描述型台账对齐到 R441 截面：核对单到 199,212（新起 <code>### Round 441</code> 章）、短链总账到 93,648、阅读地图到 135,353、导航审计到 96,623、对账页到 9,081，五份合计 529,176 → 533,917（<code>3ae51e5</code>、<code>f99d331</code>）；建档 5,923（<code>9bf8524</code> 经 <code>fee035d</code> 订正）</td></tr>'

CARD442 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-442.md"><b>Round 442</b>\u3000将五份描述型台账推到 R441 截面：核对单到 199,212（新起 <code>### Round 441</code> 章）、短链总账到 93,648、阅读地图到 135,353、导航审计到 96,623、对账页到 9,081，五份合计 529,176 → 533,917（<code>3ae51e5</code>、<code>f99d331</code>）；建档 5,923（<code>9bf8524</code>）。</a></li>'

CARD441 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-441.md"><b>Round 441</b>\u3000将索引与站点两笔同做、末者建档：索引两页到 242,594 与 216,348（<code>de7a442</code>）、站点三页到 195,367 / 21,765 / 92,067（<code>c85f8be</code>），<code>map.html</code> 补第 435、436 行、<code>now.html</code> 四卡换 440–437；十六页合计 545,006 → 547,133；建档 5,838（<code>73439ca</code>）。</a></li>'

LEDGER_OLD = '现写到 <code>round-440.md</code>（R36 起共四百零五份）'
LEDGER_NEW = '现写到 <code>round-442.md</code>（R36 起共四百零七份）'
TAIL_OLD = '（二百八十五条、二十四万零八百三十六字节，已排到第 437 行）'
TAIL_NEW = '（二百八十七条、二十四万四千二百八十一字节，已排到第 439 行）'

SEG441 = ' Round 441 将索引与站点两笔同做、末者建档：索引两页到 242,594 与 216,348（<code>de7a442</code>）、站点三页到 195,367 / 21,765 / 92,067（<code>c85f8be</code>），<code>map.html</code> 补第 435、436 行、<code>now.html</code> 四卡换 440–437；十六页合计 545,006 → 547,133；建档 5,838（<code>73439ca</code>）。'

SEG442 = ' Round 442 将五份描述型台账推到 R441 截面：核对单到 199,212（新起 <code>### Round 441</code> 章）、短链总账到 93,648、阅读地图到 135,353、导航审计到 96,623、对账页到 9,081（<code>3ae51e5</code>、<code>f99d331</code>）；建档 5,923（<code>9bf8524</code>）；十六页合计仍 547,133。'


def edit_map():
    text = MAP.read_text()
    assert text.count(MAP_ANCHOR_OLD) == 1, text.count(MAP_ANCHOR_OLD)
    assert text.count(CHAIN_OLD) == 1, text.count(CHAIN_OLD)
    text = text.replace(MAP_ANCHOR_OLD, MAP_ANCHOR_NEW)
    text = text.replace(CHAIN_OLD, CHAIN_NEW)
    M = text.split(NL)
    assert M[612].startswith('<tr><td>435</td>'), M[612][:20]
    assert M[613].startswith('<tr><td>436</td>'), M[613][:20]
    assert M[614] == '    </table>', repr(M[614])
    new = M[:614] + [ROW437, ROW438] + M[614:]
    MAP.write_text(NL.join(new))


def edit_now():
    text = NOW.read_text()
    assert text.count(LEDGER_OLD) == 1, text.count(LEDGER_OLD)
    assert text.count(TAIL_OLD) == 1, text.count(TAIL_OLD)
    text = text.replace(LEDGER_OLD, LEDGER_NEW).replace(TAIL_OLD, TAIL_NEW)
    N = text.split(NL)
    assert N[110] == '    </ul>', repr(N[110])
    assert N[106].find('round-440.md') > 0, N[106][:60]
    assert N[107].find('round-439.md') > 0, N[107][:60]
    assert N[108].find('round-438.md') > 0, N[108][:60]
    assert N[109].find('round-437.md') > 0, N[109][:60]
    new = N[:106] + [CARD442, CARD441, N[106], N[107]] + N[110:]
    NOW.write_text(NL.join(new))


def edit_index():
    text = IDX.read_text()
    I = text.split(NL)
    assert I[126].endswith('十六页合计仍 545,006。'), I[126][-30:]
    assert I[128].count('round-440') == 2, I[128].count('round-440')
    I[126] = I[126] + SEG441 + SEG442
    I[128] = I[128].replace('round-440', 'round-442').replace('第 440 轮', '第 442 轮')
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
        if NEW_SIZES[k]:
            assert sizes1[k] == NEW_SIZES[k], (k, sizes1[k], NEW_SIZES[k])
    if TOTAL1:
        assert total1 == TOTAL1, (total1, TOTAL1)
    print('ok')


if __name__ == '__main__':
    main()
