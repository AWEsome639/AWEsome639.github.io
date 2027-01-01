# -*- coding: utf-8 -*-
"""Round 303: site three pages."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MAP = os.path.join(ROOT, 'map.html')
NOW = os.path.join(ROOT, 'now.html')
IDX = os.path.join(ROOT, 'index.html')

ROW = (
    '<tr><td>302</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/round-302.md</code>、<code>docs/ci/</code>、<code>map.html</code>、'
    '<code>now.html</code>、<code>index.html</code></td><td>'
    '索引两页接上第 301 行、补记页到 93,240、主索引 107,815、份数句到二百六十六份；'
    '站点三页一笔到 85,284 / 21,782 / 30,633，Now 四卡换 298–301、台账句到一百五十二条、'
    '九万三千二百四十字节，now 只长 42 字节；四份描述型台账分两支收口到十六页合计 375,633；'
    '建档 2,997；两处错都落在核对单里：行首空白也是内容、干跑打印的长度不可当改前值</td></tr>'
)

CARD = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
    'round-302.md"><b>Round 302</b>　索引两页接上第 301 行、份数句到二百六十六份（<code>189689e</code>）；'
    '站点三页一笔到 85,284 / 21,782 / 30,633（<code>2956518</code>）；'
    '四份描述型台账分两支收口到 375,633（<code>4000cdb</code> / <code>32e7f59</code>）；'
    '建档 2,997（<code>d459a4d</code>）；另记一错：行首空白也是内容。</li>'
)

OLD_LEDGER = (
    '现写到 <code>round-301.md</code>（R36 起共二百六十六份），另有一份主索引和一份 153 起的补记'
    '（一百五十二条、九万三千二百四十字节，已排到第 301 行）'
)
NEW_LEDGER = (
    '现写到 <code>round-302.md</code>（R36 起共二百六十七份），另有一份主索引和一份 153 起的补记'
    '（一百五十三条、九万四千五百七十七字节，已排到第 302 行）'
)

OLD_MAPSENT = '表已排到第 301 行'
NEW_MAPSENT = '表已排到第 302 行'
OLD_ROWNOTE = '第 301 行是 Round 302 补的，'
NEW_ROWNOTE = '第 301 行是 Round 302 补的，第 302 行是 Round 303 补的，'

OLD_IDXEND = '另有两笔 runner 修正（`0e609ec` / `4eeb538`）：单行 `run` 段被 YAML 断在冒号加空格上。'
NEW_IDXEND = OLD_IDXEND + (
    'R302 站点一笔（`2956518`）：map 接上第 301 行、到 85,284，now 四卡换 298–301、到 21,782，'
    '首页 `Latest` 补 R301 一段、到 30,633，十六页合计 375,633；主页索引两页接上第 300 行、'
    '到 93,240 与 107,815（`189689e`），四份描述型台账分两支收口（`4000cdb` / `32e7f59`），'
    '建档 2,997（`d459a4d`）；第六节轮次表补第 301 行。另记：`<ul class="now">` 那行行首还有四个空格，'
    '按整行比对会零命中。'
)

OLD_IDXLINK = (
    '分轮记录见第 301 轮 '
    '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-301.md">round-301</a>。'
)
NEW_IDXLINK = (
    '分轮记录见第 302 轮 '
    '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-302.md">round-302</a>。'
)

# ---- map.html ----
s = open(MAP, encoding='utf-8').read()
L = s.split('\n')
pos = [i for i, l in enumerate(L) if l.startswith('<tr><td>301</td>')]
assert len(pos) == 1, 'map 301 row %r' % (pos,)
assert L[pos[0] + 1] == '    </table>', 'not table end: %r' % L[pos[0] + 1]
L.insert(pos[0] + 1, ROW)
s2 = '\n'.join(L)
assert s2.count(ROW) == 1 and s2.count('<tr><td>302</td>') == 1
assert s2.count(OLD_MAPSENT) == 1, 'map sentence %d' % s2.count(OLD_MAPSENT)
s2 = s2.replace(OLD_MAPSENT, NEW_MAPSENT)
assert s2.count(OLD_ROWNOTE) == 1
s2 = s2.replace(OLD_ROWNOTE, NEW_ROWNOTE)

# ---- now.html ----
n = open(NOW, encoding='utf-8').read()
nl = n.split('\n')
u = [i for i, l in enumerate(nl) if l.strip() == '<ul class="now">']
assert len(u) == 3, 'now ul %r' % (u,)
card_ul = [i for i in u if 'class="round" href' in nl[i + 1]]
assert len(card_ul) == 1, 'now card ul %r' % (card_ul,)
start = card_ul[0]
cards = [i for i in range(start + 1, start + 8) if 'class="round" href' in nl[i]]
assert len(cards) == 4, 'now cards %r' % (cards,)
assert 'round-301.md' in nl[cards[0]] and 'round-298.md' in nl[cards[3]]
drop = [i for i in cards if 'round-298.md' in nl[i]]
assert len(drop) == 1
del nl[drop[0]]
nl.insert(start + 1, CARD)
n2 = '\n'.join(nl)
assert n2.count(CARD) == 1 and n2.count('round-298.md') == 0
assert n2.count('round-302.md') >= 1
assert n2.count(OLD_LEDGER) == 1, 'now ledger %d' % n2.count(OLD_LEDGER)
n2 = n2.replace(OLD_LEDGER, NEW_LEDGER)

# ---- index.html ----
i3 = open(IDX, encoding='utf-8').read()
assert i3.count(OLD_IDXEND) == 1, 'index tail %d' % i3.count(OLD_IDXEND)
i4 = i3.replace(OLD_IDXEND, NEW_IDXEND)
assert i4.count(OLD_IDXLINK) == 1, 'index link %d' % i4.count(OLD_IDXLINK)
i4 = i4.replace(OLD_IDXLINK, NEW_IDXLINK)

if os.environ.get('DRY'):
    print('map', len(s.encode()), '->', len(s2.encode()))
    print('now', len(n.encode()), '->', len(n2.encode()))
    print('idx', len(i3.encode()), '->', len(i4.encode()))
    sys.exit(0)

open(MAP, 'w', encoding='utf-8').write(s2)
open(NOW, 'w', encoding='utf-8').write(n2)
open(IDX, 'w', encoding='utf-8').write(i4)
print('ok', len(s2.encode()), len(n2.encode()), len(i4.encode()))
