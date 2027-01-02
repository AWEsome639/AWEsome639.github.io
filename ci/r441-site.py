#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R441 站点笔：map 补第 435、436 两行并续链尾，now 四卡换 440–437、台账句推到 round-440，
index 的 Latest 续 R439、R440 两段并将轮次链接推到 440。

改前字节先取（sizes0），任何写操作之前。DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

NL = chr(10)

OLD_SIZES = {'map': 193939, 'now': 21765, 'index': 91368}
NEW_SIZES = {'map': 195367, 'now': 21765, 'index': 92067}
TOTAL0 = 545006
TOTAL1 = 547133

MAP_ANCHOR_OLD = '表已排到第 434 行，从 01 到现在一条不欠'
MAP_ANCHOR_NEW = '表已排到第 436 行，从 01 到现在一条不欠'

CHAIN_OLD = '第 434 行是 Round 438 补的，落点与一句话都取自各轮自己的档案'
CHAIN_NEW = '第 434 行是 Round 438 补的，第 435 行是 Round 439 补的，第 436 行是 Round 440 补的，落点与一句话都取自各轮自己的档案'

ROW435 = '<tr><td>435</td><td><code>docs/ci/r439-index.py</code>、<code>ci/r439-site.py</code>、<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/rounds/round-439.md</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>将索引与站点两笔同做、末者建档：索引两页到 240,836 与 215,273、份数句到四百份，站点三页到 193,939 / 21,765 / 91,368（<code>d1619a8</code>），<code>map.html</code> 补第 433、434 行、<code>now.html</code> 四卡换 438–435；十六页合计 542,901 → 545,006；建档 6,156（<code>79f004c</code>）</td></tr>'

ROW436 = '<tr><td>436</td><td><code>docs/ci/r440-ledgers-a.py</code>、<code>docs/ci/r440-ledgers-b.py</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-440.md</code></td><td>将五份描述型台账对齐到 R439 截面：核对单到 196,395（新起 <code>### Round 439</code> 章）、短链总账到 92,968、阅读地图到 134,770、导航审计到 96,035、对账页到 9,008，五份合计 523,899 → 529,176（<code>3ea1e22</code>、<code>1d69e0c</code>）；建档 6,361（<code>9aa6f5a</code>，sha1 <code>b6f6993b3c</code>）</td></tr>'

CARD440 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-440.md"><b>Round 440</b>\u3000将五份描述型台账推到 R439 截面：核对单到 196,395（新起 <code>### Round 439</code> 章）、短链总账到 92,968、阅读地图到 134,770、导航审计到 96,035、对账页到 9,008，五份合计 523,899 → 529,176（<code>3ea1e22</code>、<code>1d69e0c</code>）；建档 6,361（<code>9aa6f5a</code>）。</a></li>'

CARD439 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-439.md"><b>Round 439</b>\u3000将索引与站点两笔同做、末者建档：索引两页到 240,836 与 215,273（<code>0f4428c</code>）、站点三页到 193,939 / 21,765 / 91,368（<code>d1619a8</code>），<code>map.html</code> 补第 433、434 行、<code>now.html</code> 四卡换 438–435；十六页合计 542,901 → 545,006；建档 6,156（<code>79f004c</code>）。</a></li>'

LEDGER_OLD = '现写到 <code>round-438.md</code>（R36 起共四百零三份）'
LEDGER_NEW = '现写到 <code>round-440.md</code>（R36 起共四百零五份）'
TAIL_OLD = '（二百八十三条、二十四万零八百三十六字节，已排到第 435 行）'
TAIL_NEW = '（二百八十五条、二十四万零八百三十六字节，已排到第 437 行）'

SEG439 = ' Round 439 将索引与站点两笔同做、末者建档：索引两页到 240,836 与 215,273（<code>0f4428c</code>）、站点三页到 193,939 / 21,765 / 91,368（<code>d1619a8</code>），<code>map.html</code> 补第 433、434 行、<code>now.html</code> 四卡换 438–435；十六页合计 542,901 → 545,006；建档 6,156（<code>79f004c</code>）。'

SEG440 = ' Round 440 将五份描述型台账推到 R439 截面：核对单到 196,395（新起 <code>### Round 439</code> 章）、短链总账到 92,968、阅读地图到 134,770、导航审计到 96,035、对账页到 9,008（<code>3ea1e22</code>、<code>1d69e0c</code>）；建档 6,361（<code>9aa6f5a</code>）；十六页合计仍 545,006。'


def edit_map():
    text = MAP.read_text()
    assert text.count(MAP_ANCHOR_OLD) == 1, text.count(MAP_ANCHOR_OLD)
    assert text.count(CHAIN_OLD) == 1, text.count(CHAIN_OLD)
    text = text.replace(MAP_ANCHOR_OLD, MAP_ANCHOR_NEW)
    text = text.replace(CHAIN_OLD, CHAIN_NEW)
    M = text.split(NL)
    assert M[610].startswith('<tr><td>433</td>'), M[610][:20]
    assert M[611].startswith('<tr><td>434</td>'), M[611][:20]
    assert M[612] == '    </table>', repr(M[612])
    new = M[:612] + [ROW435, ROW436] + M[612:]
    MAP.write_text(NL.join(new))


def edit_now():
    text = NOW.read_text()
    assert text.count(LEDGER_OLD) == 1, text.count(LEDGER_OLD)
    assert text.count(TAIL_OLD) == 1, text.count(TAIL_OLD)
    text = text.replace(LEDGER_OLD, LEDGER_NEW).replace(TAIL_OLD, TAIL_NEW)
    N = text.split(NL)
    assert N[110] == '    </ul>', repr(N[110])
    assert N[106].find('round-438.md') > 0, N[106][:60]
    assert N[107].find('round-437.md') > 0, N[107][:60]
    assert N[108].find('round-436.md') > 0, N[108][:60]
    assert N[109].find('round-435.md') > 0, N[109][:60]
    new = N[:106] + [CARD440, CARD439, N[106], N[107]] + N[110:]
    NOW.write_text(NL.join(new))


def edit_index():
    text = IDX.read_text()
    I = text.split(NL)
    assert I[126].endswith('十六页合计仍 542,901。'), I[126][-30:]
    assert I[128].count('round-438') == 2, I[128].count('round-438')
    I[126] = I[126] + SEG439 + SEG440
    I[128] = I[128].replace('round-438', 'round-440').replace('第 438 轮', '第 440 轮')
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
