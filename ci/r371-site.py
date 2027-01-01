import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

ROW366 = (
    '<tr><td>366</td><td><code>docs/ci/r370-ledger-a.py</code>、<code>docs/ci/r370-ledger-b.py</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-370.md</code></td>'
    '<td>只将五份描述型台账推到 R369 现量：核对单到 116,469、短链总账到 70,980、'
    '阅读地图到 113,336、导航审计到 67,092、对账页到 6,380；五文件一笔落库（<code>a8b193c</code>）；'
    '建档 3,145（<code>df88d43</code>）</td></tr>'
)

CARD370 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-370.md">'
    '<b>Round 370</b>\u3000只将五份描述型台账推到 R369 现量：核对单到 116,469、短链总账到 70,980、'
    '阅读地图到 113,336、导航审计到 67,092、对账页到 6,380，五文件一笔落库（<code>a8b193c</code>）；'
    '建档 3,145（<code>df88d43</code>）。</a></li>'
)

CARD369 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-369.md">'
    '<b>Round 369</b>\u3000补上 R368 之后欠下的索引与站点两笔：索引两页到 176,942 与 179,094、'
    '站点三页到 150,324 / 21,751 / 68,200，<code>map.html</code> 补第 365 行、'
    '<code>now.html</code> 四卡换 368–365；建档 3,284（<code>fc70709</code>）。</a></li>'
)

SEG369 = (
    ' Round 369 补上 R368 之后欠下的索引与站点两笔：索引两页到 176,942 与 179,094（<code>9dbe83b</code>）、'
    '站点三页到 150,324 / 21,751 / 68,200（<code>dd5412a</code>），<code>map.html</code> 补第 365 行、'
    '<code>now.html</code> 四卡换 368–365；十六页合计 478,209；建档 3,284（<code>fc70709</code>）。'
)

SEG370 = (
    ' Round 370 将五份描述型台账推到 R369 现量：核对单到 116,469、短链总账到 70,980、'
    '阅读地图到 113,336、导航审计到 67,092、对账页到 6,380（<code>a8b193c</code>）；'
    '建档 3,145（<code>df88d43</code>）。'
)

# ---- map.html ----
L = MAP.read_text().split('\n')
assert L[542].startswith('<tr><td>365</td>'), L[542][:40]
assert L[543] == '    </table>', repr(L[543])
L[543:543] = [ROW366]
assert L[543].startswith('<tr><td>366</td>') and L[544] == '    </table>'
s1, s2 = 545, 546
assert L[s1].startswith('    <p style="margin-top:14px">表已排到第 365 行'), L[s1][:70]
assert L[s2].startswith('    <p style="margin-top:14px">表已排到第 364 行'), L[s2][:70]
OLD_CHAIN = '第 364 行与第 365 行是 Round 369 补的，落点'
NEW_CHAIN = '第 364 行与第 365 行是 Round 369 补的，第 366 行是 Round 370 补的，落点'
A1, A2 = L[s1], L[s2]
assert A1.count(OLD_CHAIN) == 1 and A2.count(OLD_CHAIN) == 1
L[s1] = A1.replace(OLD_CHAIN, NEW_CHAIN)
L[s2] = A2.replace(OLD_CHAIN, NEW_CHAIN)
assert L[s1].count(NEW_CHAIN) == 1 and L[s2].count(NEW_CHAIN) == 1
L[s1] = L[s1].replace('表已排到第 365 行', '表已排到第 366 行', 1)
L[s2] = L[s2].replace('表已排到第 364 行', '表已排到第 365 行', 1)
assert '表已排到第 366 行' in L[s1] and '表已排到第 365 行' in L[s2]
assert len([1 for x in L if x.startswith('<tr><td>')]) == 254
assert len([1 for x in L if '第 366 行是 Round 370 补的' in x]) == 2
new_map = '\n'.join(L)
MAP.write_text(new_map)

# ---- now.html ----
N = NOW.read_text().split('\n')
led = N[95]
for old in ('round-368.md', '三百三十三份', '二百一十三条', '十七万六千九百四十二字节', '第 365 行'):
    assert led.count(old) == 1, (old, led.count(old))
led = (led.replace('round-368.md', 'round-369.md')
          .replace('三百三十三份', '三百三十四份')
          .replace('二百一十三条', '二百一十五条')
          .replace('十七万六千九百四十二字节', '十七万八千八百四十九字节')
          .replace('第 365 行', '第 367 行'))
assert 'round-369.md' in led and '三百三十四份' in led and '第 367 行' in led
N[95] = led

cards = [i for i, x in enumerate(N) if x.startswith('<li><a class="round"')]
assert len(cards) == 4, cards
first = cards[0]
assert 'round-368.md"><b>' in N[first], N[first][:120]
N[first:first] = [CARD370, CARD369]
cards = [i for i, x in enumerate(N) if x.startswith('<li><a class="round"')]
assert len(cards) == 6, cards
drop = [i for i in cards if 'round-366.md"><b>' in N[i] or 'round-365.md"><b>' in N[i]]
assert len(drop) == 2, drop
for i in sorted(drop, reverse=True):
    del N[i]
cards = [i for i, x in enumerate(N) if x.startswith('<li><a class="round"')]
assert len(cards) == 4, cards
order = [re.search(r'round-(\d+)\.md"><b>', N[i]).group(1) for i in cards]
assert order == ['370', '369', '368', '367'], order
new_now = '\n'.join(N)
NOW.write_text(new_now)

# ---- index.html ----
I = IDX.read_text().split('\n')
assert 'Round 368 将五份描述型台账推到 R367 现量' in I[126], I[126][-120:]
assert I[126].endswith('（<code>c106a061</code>）。'), repr(I[126][-30:])
I[126] = I[126] + SEG369 + SEG370
assert I[126].endswith('建档 3,145（<code>df88d43</code>）。')
assert I[127] == '' or I[127].startswith('    '), repr(I[127][:40])
tail = I[128]
assert tail.count('round-368') == 2, tail.count('round-368')
assert '第 368 轮' in tail
I[128] = (tail.replace('第 368 轮', '第 370 轮')
              .replace('round-368.md">round-368</a>', 'round-370.md">round-370</a>'))
assert 'round-370.md">round-370</a>' in I[128] and 'round-368' not in I[128]
new_idx = '\n'.join(I)
IDX.write_text(new_idx)

print('map', 150324, '->', len(new_map.encode()))
print('now', 21751, '->', len(new_now.encode()))
print('index', 68200, '->', len(new_idx.encode()))
rows = len([1 for x in (ROOT / 'map.html').parent.joinpath('map.html').read_text().split('\n') if x.startswith('<tr><td>')])
print('map tr rows', rows)
if os.environ.get('DRY'):
    sys.exit(0)
