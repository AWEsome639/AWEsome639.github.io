#!/usr/bin/env python3
"""Round 369, site half: map rows 364/365, now cards 368-365, index Latest segments for R367 and R368."""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

SP = '\u3000'
TAIL_BYTES = 176942

MAP364 = (
    '<tr><td>364</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
    '<td>补 R366 之后欠下的索引与站点两笔：索引两页到 174,923 与 178,221（份数句到三百二十八份）；'
    '站点三页到 149,165 / 21,785 / 67,554，map 补第 363 行、now 四卡换 366–363、首页续 R366 一段；'
    '数据两笔落库（<code>801043d</code> / <code>0df2e3e</code>）；建档 2,761（<code>70fccc3</code>）</td></tr>'
)
MAP365 = (
    '<tr><td>365</td><td><code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、'
    '<code>docs/rounds/round-368.md</code></td>'
    '<td>只将五份描述型台账推到 R367 现量：核对单到 115,262、短链总账到 70,317、阅读地图到 112,694、'
    '导航审计到 66,542、对账页到 6,307；五文件一笔落库（<code>7d59641</code>）；建档 3,082（<code>c106a061</code>）</td></tr>'
)

CARD368 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-368.md">'
    '<b>Round 368</b>' + SP + '只将五份描述型台账推到 R367 现量：核对单到 115,262（<code>7d59641</code>）、'
    '短链总账到 70,317、阅读地图到 112,694、导航审计到 66,542、对账页到 6,307；'
    '另订正 R367 建档两处估数，末者建档 3,082（<code>c106a061</code>）。</a></li>'
)
CARD367 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-367.md">'
    '<b>Round 367</b>' + SP + '补 R366 之后欠下的索引与站点两笔：索引两页到 174,923 与 178,221（<code>801043d</code>）、'
    '站点三页到 149,165 / 21,785 / 67,554（<code>0df2e3e</code>），<code>map.html</code> 补第 363 行、'
    '<code>now.html</code> 四卡换 366–363；建档 2,761（<code>70fccc3</code>，R368 订正为 3,039）。</a></li>'
)

SEG367 = (
    ' Round 367 补 R366 之后欠下的索引与站点两笔：索引两页到 174,923 与 178,221'
    '（<code>801043d</code>）、站点三页到 149,165 / 21,785 / 67,554（<code>0df2e3e</code>），'
    '<code>map.html</code> 补第 363 行、<code>now.html</code> 四卡换 366–363；建档 2,761'
    '（<code>70fccc3</code>，R368 订正为 3,039）。'
)
SEG368 = (
    ' Round 368 将五份描述型台账推到 R367 现量：核对单到 115,262、短链总账到 70,317、'
    '阅读地图到 112,694、导航审计到 66,542、对账页到 6,307（<code>7d59641</code>），'
    '另订正 R367 建档两处估数（<code>7308830</code>）；建档 3,082（<code>c106a061</code>）。'
)

OLD_LEDGER = ('现写到 <code>round-366.md</code>（R36 起共三百三十一份），另有一份主索引和一份 153 起的补记'
              '（二百一十一条、十七万四千九百二十三字节，已排到第 363 行）')
NEW_LEDGER = ('现写到 <code>round-368.md</code>（R36 起共三百三十三份），另有一份主索引和一份 153 起的补记'
              '（二百一十三条、十七万六千九百四十二字节，已排到第 365 行）')

OLD_CRUMB = ('分轮记录见第 358 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/'
             'docs/rounds/round-359.md">round-358</a>。')
NEW_CRUMB = ('分轮记录见第 368 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/'
             'docs/rounds/round-368.md">round-368</a>。')


def main():
    MT = MAP.read_text()
    assert MT.count('<tr><td>364</td>') == 0
    assert MT.count('<tr><td>365</td>') == 0
    M = MT.split('\n')
    assert M[540].startswith('<tr><td>363</td>'), M[540][:40]
    assert M[541] == '    </table>', repr(M[541][:20])
    assert '表已排到第 363 行' in M[542] and '表已排到第 362 行' in M[543]
    assert M[542].count('，落点与一句话都取自') == 1 and M[543].count('，落点与一句话都取自') == 1
    M.insert(541, MAP365)
    M.insert(541, MAP364)
    assert M[541].startswith('<tr><td>364</td>') and M[542].startswith('<tr><td>365</td>')
    assert M[543] == '    </table>'
    M[544] = M[544].replace('表已排到第 363 行', '表已排到第 365 行')
    M[545] = M[545].replace('表已排到第 362 行', '表已排到第 364 行')
    for i in (544, 545):
        M[i] = M[i].replace('，落点与一句话都取自', '，第 364 行与第 365 行是 Round 369 补的，落点与一句话都取自')
    new_map = '\n'.join(M)
    assert new_map.count('表已排到第 365 行') == 1 and new_map.count('表已排到第 364 行') == 1
    assert new_map.count('第 364 行与第 365 行是 Round 369 补的') == 2
    assert new_map.count('第 363 行是 Round 367 补的') == 2

    NT = NOW.read_text()
    assert NT.count(OLD_LEDGER) == 1, NT.count(OLD_LEDGER)
    assert NT.count('round-368.md') == 0 and NT.count('round-367.md') == 0
    N = NT.split('\n')
    assert N[95].count(OLD_LEDGER) == 1
    N[95] = N[95].replace(OLD_LEDGER, NEW_LEDGER)
    cards = [i for i, l in enumerate(N) if l.startswith('<li><a class="round"')]
    assert len(cards) == 4, cards
    assert 'rounds/round-366.md"><b>' in N[cards[0]]
    assert 'rounds/round-365.md"><b>' in N[cards[1]]
    assert 'rounds/round-364.md"><b>' in N[cards[2]]
    assert 'rounds/round-363.md"><b>' in N[cards[3]]
    del N[cards[3]]
    del N[cards[2]]
    N.insert(cards[0], CARD367)
    N.insert(cards[0], CARD368)
    new_now = '\n'.join(N)
    assert new_now.count(NEW_LEDGER) == 1
    assert new_now.count(OLD_LEDGER) == 0
    assert new_now.count('round-368.md') == 2 and new_now.count('round-367.md') == 1
    assert new_now.count('rounds/round-363.md"><b>') == 0 and new_now.count('rounds/round-364.md"><b>') == 0
    assert new_now.count('<li><a class="round"') == 4
    assert new_now.count('十七万六千九百四十二字节') == 1

    IT = IDX.read_text()
    assert IT.count(OLD_CRUMB) == 1, IT.count(OLD_CRUMB)
    assert IT.count('Round 367 ') == 0 and IT.count('Round 368 ') == 0
    I = IT.split('\n')
    assert I[126].startswith('    <b>Latest:</b> ')
    assert I[126].endswith('建档 3,475（<code>691139b</code>）。'), I[126][-60:]
    I[126] = I[126] + SEG367 + SEG368
    I[128] = I[128].replace(OLD_CRUMB, NEW_CRUMB)
    new_idx = '\n'.join(I)
    assert new_idx.count('Round 367 ') == 1 and new_idx.count('Round 368 ') == 1
    assert new_idx.count('<code>801043d</code>') == 1
    assert new_idx.count('round-368.md') == 1
    for k in ('Round 367 ', 'Round 368 ', '<code>801043d</code>', '<code>0df2e3e</code>'):
        print('idx count', k, new_idx.count(k))

    print('map', len(MT.encode()), '->', len(new_map.encode()))
    print('now', len(NT.encode()), '->', len(new_now.encode()))
    print('idx', len(IT.encode()), '->', len(new_idx.encode()))
    if os.environ.get('DRY'):
        sys.exit(0)
    MAP.write_text(new_map)
    NOW.write_text(new_now)
    IDX.write_text(new_idx)


main()
