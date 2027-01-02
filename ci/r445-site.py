#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R445 站点笔：map 补第 439、440 两行并续链尾，now 四卡换 444–441、台账句推到 round-444，
index 的 Latest 续 R443、R444 两段并将轮次链接推到 444。

改前字节先取（sizes0），任何写操作之前。DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

NL = chr(10)

OLD_SIZES = {'map': 196802, 'now': 21768, 'index': 92766}
NEW_SIZES = {'map': 198237, 'now': 21800, 'index': 93497}
TOTAL0 = 549270
TOTAL1 = 551468

MAP_ANCHOR_OLD = '表已排到第 438 行，从 01 到现在一条不欠'
MAP_ANCHOR_NEW = '表已排到第 440 行，从 01 到现在一条不欠'

CHAIN_OLD = '第 438 行是 Round 442 补的，落点与一句话都取自各轮自己的档案'
CHAIN_NEW = '第 438 行是 Round 442 补的，第 439 行是 Round 443 补的，第 440 行是 Round 444 补的，落点与一句话都取自各轮自己的档案'

ROW439 = '<tr><td>439</td><td><code>ci/r443-site.py</code>、<code>docs/ci/r443-index.py</code>、<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/rounds/round-443.md</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>将索引与站点两笔同做、末者建档：索引两页到 244,281 与 217,424、份数句到四百零四份，站点三页到 196,802 / 21,768 / 92,766（<code>c4a194b</code>），<code>map.html</code> 补第 437、438 行、<code>now.html</code> 四卡换 442–439；十六页合计 547,133 → 549,270；建档 5,456（<code>7342c3c</code> 经 <code>00cac53</code> 订正）</td></tr>'

ROW440 = '<tr><td>440</td><td><code>docs/ci/r444-ledgers-a.py</code>、<code>docs/ci/r444-ledgers-b.py</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-444.md</code></td><td>将五份描述型台账对齐到 R443 截面：核对单到 202,133（新起 <code>### Round 443</code> 章）、短链总账到 94,334、阅读地图到 135,929、导航审计到 97,216、对账页到 9,154，五份合计 533,917 → 538,766（<code>ac489cc</code>、<code>86f66cf</code>）；建档 6,587（<code>08f30fb</code>）</td></tr>'

CARD444 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-444.md"><b>Round 444</b>\u3000将五份描述型台账推到 R443 截面：核对单到 202,133（新起 <code>### Round 443</code> 章）、短链总账到 94,334、阅读地图到 135,929、导航审计到 97,216、对账页到 9,154，五份合计 533,917 → 538,766（<code>ac489cc</code>、<code>86f66cf</code>）；建档 6,587（<code>08f30fb</code>）。</a></li>'

CARD443 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-443.md"><b>Round 443</b>\u3000将索引与站点两笔同做、末者建档：索引两页到 244,281 与 217,424（<code>cdde548</code>）、站点三页到 196,802 / 21,768 / 92,766（<code>c4a194b</code>），<code>map.html</code> 补第 437、438 行、<code>now.html</code> 四卡换 442–439；十六页合计 547,133 → 549,270；建档 5,456（<code>7342c3c</code> 经 <code>00cac53</code> 订正）。</a></li>'

LEDGER_OLD = '现写到 <code>round-442.md</code>（R36 起共四百零七份）'
LEDGER_NEW = '现写到 <code>round-444.md</code>（R36 起共四百零九份）'
TAIL_OLD = '（二百八十七条、二十四万四千二百八十一字节，已排到第 439 行）'
TAIL_NEW = '（二百八十九条、二十四万五千九百九十一字节，已排到第 441 行）'

SEG443 = ' Round 443 将索引与站点两笔同做、末者建档：索引两页到 244,281 与 217,424（<code>cdde548</code>）、站点三页到 196,802 / 21,768 / 92,766（<code>c4a194b</code>），<code>map.html</code> 补第 437、438 行、<code>now.html</code> 四卡换 442–439；十六页合计 547,133 → 549,270；建档 5,456（<code>7342c3c</code> 经 <code>00cac53</code> 订正）。'

SEG444 = ' Round 444 将五份描述型台账推到 R443 截面：核对单到 202,133（新起 <code>### Round 443</code> 章）、短链总账到 94,334、阅读地图到 135,929、导航审计到 97,216、对账页到 9,154（<code>ac489cc</code>、<code>86f66cf</code>）；建档 6,587（<code>08f30fb</code>）；十六页合计仍 549,270。'


def edit_map():
    text = MAP.read_text()
    assert text.count(MAP_ANCHOR_OLD) == 1, text.count(MAP_ANCHOR_OLD)
    assert text.count(CHAIN_OLD) == 1, text.count(CHAIN_OLD)
    text = text.replace(MAP_ANCHOR_OLD, MAP_ANCHOR_NEW)
    text = text.replace(CHAIN_OLD, CHAIN_NEW)
    M = text.split(NL)
    assert M[614].startswith('<tr><td>437</td>'), M[614][:20]
    assert M[615].startswith('<tr><td>438</td>'), M[615][:20]
    assert M[616] == '    </table>', repr(M[616])
    new = M[:616] + [ROW439, ROW440] + M[616:]
    MAP.write_text(NL.join(new))


def edit_now():
    text = NOW.read_text()
    assert text.count(LEDGER_OLD) == 1, text.count(LEDGER_OLD)
    assert text.count(TAIL_OLD) == 1, text.count(TAIL_OLD)
    text = text.replace(LEDGER_OLD, LEDGER_NEW).replace(TAIL_OLD, TAIL_NEW)
    N = text.split(NL)
    assert N[110] == '    </ul>', repr(N[110])
    assert N[106].find('round-442.md') > 0, N[106][:60]
    assert N[107].find('round-441.md') > 0, N[107][:60]
    assert N[108].find('round-440.md') > 0, N[108][:60]
    assert N[109].find('round-439.md') > 0, N[109][:60]
    new = N[:106] + [CARD444, CARD443, N[106], N[107]] + N[110:]
    NOW.write_text(NL.join(new))


def edit_index():
    text = IDX.read_text()
    I = text.split(NL)
    assert I[126].endswith('十六页合计仍 547,133。'), I[126][-30:]
    assert I[128].count('round-442') == 2, I[128].count('round-442')
    assert I[128].count('第 442 轮') == 1, I[128].count('第 442 轮')
    I[126] = I[126] + SEG443 + SEG444
    I[128] = I[128].replace('round-442', 'round-444').replace('第 442 轮', '第 444 轮')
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
