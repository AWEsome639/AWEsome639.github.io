#!/usr/bin/env python3
"""Round 381：map.html 补第 375、376 行并把表后句推到第 376 行；now.html 换四卡与台账句；index.html 续两段。"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'
DRY = os.environ.get('DRY') == '1'

ROW375 = ("<tr><td>375</td><td><code>docs/ci/r379-index.py</code>、<code>docs/ci/r379-site.py</code>、"
          "<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、"
          "<code>map.html</code>、<code>now.html</code>、<code>index.html</code>、"
          "<code>docs/rounds/round-379.md</code></td><td>"
          "补上 R377、R378 两轮欠下的索引与站点两笔：索引两页到 185,805 与 183,863、份数句到三百四十份；"
          "站点三页到 152,494 / 21,610 / 71,249，表后句链尾推到第 374 行；"
          "两笔数据落库（<code>8189538</code> / <code>5101dfd</code>）；建档 2,823（<code>ca77a82</code>）"
          "</td></tr>")

ROW376 = ("<tr><td>376</td><td><code>docs/ci/r380-ledger-a.py</code>、<code>docs/ci/r380-ledger-b.py</code>、"
          "<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、"
          "<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、"
          "<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-380.md</code></td><td>"
          "只将五份描述型台账从 R377 截面一步推到 R379：核对单到 123,110、短链总账到 74,302、"
          "阅读地图到 116,934、导航审计到 70,363、对账页到 6,745；"
          "五文件一笔落库（<code>674ae12</code>）；建档 2,351（<code>52ee525</code>）"
          "</td></tr>")

CHAIN_OLD = '第 374 行是 Round 378 补的，落点与一句话'
CHAIN_NEW = ('第 374 行是 Round 378 补的，第 375 行是 Round 379 补的，第 376 行是 Round 380 补的，'
             '落点与一句话')
HEAD_OLD = '表已排到第 372 行，从 01 到现在一条不欠'
HEAD_NEW = '表已排到第 376 行，从 01 到现在一条不欠'

LEDGER_OLD = ('<code>round-378.md</code>（R36 起共三百四十二份），另有一份主索引和一份 153 起的补记'
              '（二百二十三条、十八万五千八百零五字节，已排到第 375 行）；')
LEDGER_NEW = ('<code>round-380.md</code>（R36 起共三百四十四份），另有一份主索引和一份 153 起的补记'
              '（二百二十五条、十八万七千六百零九字节，已排到第 377 行）；')

CARD379 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-379.md">'
           '<b>Round 379</b>\u3000将 R377、R378 两轮欠下的索引与站点两笔补齐：索引两页到 185,805 与 183,863'
           '（<code>8189538</code>）、站点三页到 152,494 / 21,610 / 71,249（<code>5101dfd</code>），'
           '<code>map.html</code> 补第 373、374 行、<code>now.html</code> 四卡换 378–375；'
           '十六页合计 483,287；建档 2,823（<code>ca77a82</code>）。</a></li>')

CARD380 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-380.md">'
           '<b>Round 380</b>\u3000将五份描述型台账从 R377 截面一步推到 R379：核对单到 123,110、短链总账到 74,302、'
           '阅读地图到 116,934、导航审计到 70,363、对账页到 6,745，五文件一笔落库（<code>674ae12</code>）；'
           '建档 2,351（<code>52ee525</code>）。</a></li>')

LATEST_ADD = (' Round 379 将 R377、R378 两轮欠下的索引与站点两笔补齐：索引两页到 185,805 与 183,863'
              '（<code>8189538</code>）、站点三页到 152,494 / 21,610 / 71,249（<code>5101dfd</code>），'
              '<code>map.html</code> 补第 373、374 行、<code>now.html</code> 四卡换 378–375；'
              '十六页合计 483,287；建档 2,823（<code>ca77a82</code>）。'
              ' Round 380 将五份描述型台账从 R377 截面一步推到 R379：核对单到 123,110、短链总账到 74,302、'
              '阅读地图到 116,934、导航审计到 70,363、对账页到 6,745（<code>674ae12</code>）；'
              '建档 2,351（<code>52ee525</code>）。')

OLD_TAIL = ('    分轮记录见第 378 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
            'round-378.md">round-378</a>。')
NEW_TAIL = ('    分轮记录见第 380 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
            'round-380.md">round-380</a>。')

m = MAP.read_text()
L = m.split('\n')
last = max(i for i, l in enumerate(L) if l.startswith('<tr><td>'))
assert L[last].startswith('<tr><td>374<'), f'末行不是第 374 行：{L[last][:24]!r}'
assert L[last + 1].strip() == '</table>', f'末行之后不是闭合标签：{L[last + 1][:16]!r}'
L[last + 1:last + 1] = [ROW375, ROW376]
m = '\n'.join(L)
for old, new in [(CHAIN_OLD, CHAIN_NEW), (HEAD_OLD, HEAD_NEW)]:
    assert m.count(old) == 1, old
    m = m.replace(old, new)
MAP.write_text(m)

n = NOW.read_text()
assert n.count(LEDGER_OLD) == 1, '台账句对不上'
n = n.replace(LEDGER_OLD, LEDGER_NEW)
N = n.split('\n')
cards = [i for i, l in enumerate(N) if 'class="round" href' in l]
assert len(cards) == 4, f'卡片不是四张：{len(cards)}'
assert N[cards[0]].find('round-378.md') > 0 and N[cards[3]].find('round-375.md') > 0, '四卡顺序不对'
del N[cards[3]]
del N[cards[2]]
N.insert(cards[0], CARD379)
N.insert(cards[0], CARD380)
n = '\n'.join(N)
assert n.count('round-379.md') == 1 and n.count('round-380.md') == 2, '新卡与台账句的枚数不对'
NOW.write_text(n)

i = IDX.read_text()
I = i.split('\n')
r = 126
assert '<b>Latest:</b>' in I[r], '第 126 行不是 Latest'
assert I[r].endswith('建档 3,005（<code>6e218bc</code>）。'), 'Latest 尾不是 R378 那句'
I[r] = I[r] + LATEST_ADD
i = '\n'.join(I)
assert i.count(OLD_TAIL) == 1, '尾句不是第 378 轮那句'
i = i.replace(OLD_TAIL, NEW_TAIL)
IDX.write_text(i)

print('map', len(MAP.read_text().encode()))
print('now', len(NOW.read_text().encode()))
print('idx', len(IDX.read_text().encode()))

if DRY:
    raise SystemExit(0)
