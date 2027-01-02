#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R439 站点笔：map 补第 433、434 两行并续链尾，now 四卡换 438–435、台账句推到 round-438，
index 的 Latest 续 R437、R438 两段并将轮次链接推到 438。

改前字节先取（sizes0），任何写操作之前。DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

NL = chr(10)

OLD_SIZES = {'map': 192502, 'now': 21796, 'index': 90669}
NEW_SIZES = {'map': 193939, 'now': 21765, 'index': 91368}
TOTAL0 = 542901
TOTAL1 = 545006

MAP_ANCHOR_OLD = '表已排到第 432 行，从 01 到现在一条不欠'
MAP_ANCHOR_NEW = '表已排到第 434 行，从 01 到现在一条不欠'

CHAIN_OLD = '第 432 行是 Round 436 补的，落点与一句话都取自各轮自己的档案'
CHAIN_NEW = '第 432 行是 Round 436 补的，第 433 行是 Round 437 补的，第 434 行是 Round 438 补的，落点与一句话都取自各轮自己的档案'

ROW433 = '<tr><td>433</td><td><code>docs/ci/r437-index.py</code>、<code>ci/r437-site.py</code>、<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/rounds/round-437.md</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>将索引与站点两笔同做、末者建档：索引两页到 239,141 与 214,204、份数句到三百九十八份，站点三页到 192,502 / 21,796 / 90,669（<code>2e7524d</code>），<code>map.html</code> 补第 431、432 行、<code>now.html</code> 四卡换 436–433；十六页合计 540,793 → 542,901；建档 6,164（<code>f64e1d7</code>）</td></tr>'

ROW434 = '<tr><td>434</td><td><code>docs/ci/r438-ledgers-a.py</code>、<code>docs/ci/r438-ledgers-b.py</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-438.md</code></td><td>将五份描述型台账对齐到 R437 截面：核对单到 193,114（新起 <code>### Round 437</code> 章）、短链总账到 92,340、阅读地图到 134,176、导航审计到 95,334、对账页到 8,935，五份合计 518,745 → 523,899（<code>2b522b9</code>、<code>4872507</code>）；建档 7,460（<code>78b5c7f</code>，sha1 <code>3adb2fed4b</code>）</td></tr>'

CARD438 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-438.md"><b>Round 438</b>\u3000将五份描述型台账推到 R437 截面：核对单到 193,114（新起 <code>### Round 437</code> 章）、短链总账到 92,340、阅读地图到 134,176、导航审计到 95,334、对账页到 8,935，五份合计 518,745 → 523,899（<code>2b522b9</code>、<code>4872507</code>）；建档 7,460（<code>78b5c7f</code>）。</a></li>'

CARD437 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-437.md"><b>Round 437</b>\u3000将索引与站点两笔同做、末者建档：索引两页到 239,141 与 214,204（<code>477a379</code>）、站点三页到 192,502 / 21,796 / 90,669（<code>2e7524d</code>），<code>map.html</code> 补第 431、432 行、<code>now.html</code> 四卡换 436–433；十六页合计 540,793 → 542,901；建档 6,164（<code>f64e1d7</code>）。</a></li>'

LEDGER_OLD = '现写到 <code>round-436.md</code>（R36 起共四百零一份）'
LEDGER_NEW = '现写到 <code>round-438.md</code>（R36 起共四百零三份）'
TAIL_OLD = '（二百八十一条、二十三万九千一百四十一字节，已排到第 433 行）'
TAIL_NEW = '（二百八十三条、二十四万零八百三十六字节，已排到第 435 行）'

SEG437 = ' Round 437 将索引与站点两笔同做、末者建档：索引两页到 239,141 与 214,204（<code>477a379</code>）、站点三页到 192,502 / 21,796 / 90,669（<code>2e7524d</code>），<code>map.html</code> 补第 431、432 行、<code>now.html</code> 四卡换 436–433；十六页合计 540,793 → 542,901；建档 6,164（<code>f64e1d7</code>）。'

SEG438 = ' Round 438 将五份描述型台账推到 R437 截面：核对单到 193,114（新起 <code>### Round 437</code> 章）、短链总账到 92,340、阅读地图到 134,176、导航审计到 95,334、对账页到 8,935（<code>2b522b9</code>、<code>4872507</code>）；建档 7,460（<code>78b5c7f</code>）；十六页合计仍 542,901。'


def edit_map():
    text = MAP.read_text()
    assert text.count(MAP_ANCHOR_OLD) == 1, text.count(MAP_ANCHOR_OLD)
    assert text.count(CHAIN_OLD) == 1, text.count(CHAIN_OLD)
    text = text.replace(MAP_ANCHOR_OLD, MAP_ANCHOR_NEW)
    text = text.replace(CHAIN_OLD, CHAIN_NEW)
    M = text.split(NL)
    assert M[608].startswith('<tr><td>431</td>'), M[608][:20]
    assert M[609].startswith('<tr><td>432</td>'), M[609][:20]
    assert M[610] == '    </table>', repr(M[610])
    new = M[:610] + [ROW433, ROW434] + M[610:]
    MAP.write_text(NL.join(new))


def edit_now():
    text = NOW.read_text()
    assert text.count(LEDGER_OLD) == 1, text.count(LEDGER_OLD)
    assert text.count(TAIL_OLD) == 1, text.count(TAIL_OLD)
    text = text.replace(LEDGER_OLD, LEDGER_NEW).replace(TAIL_OLD, TAIL_NEW)
    N = text.split(NL)
    assert N[110] == '    </ul>', repr(N[110])
    assert N[106].find('round-436.md') > 0, N[106][:60]
    assert N[107].find('round-435.md') > 0, N[107][:60]
    assert N[108].find('round-434.md') > 0, N[108][:60]
    assert N[109].find('round-433.md') > 0, N[109][:60]
    new = N[:106] + [CARD438, CARD437, N[106], N[107]] + N[110:]
    NOW.write_text(NL.join(new))


def edit_index():
    text = IDX.read_text()
    I = text.split(NL)
    assert I[126].endswith('十六页合计仍 540,793。'), I[126][-30:]
    assert I[128].count('round-436') == 2, I[128].count('round-436')
    I[126] = I[126] + SEG437 + SEG438
    I[128] = I[128].replace('round-436', 'round-438').replace('第 436 轮', '第 438 轮')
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
