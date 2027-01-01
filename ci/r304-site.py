import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MAP_ROW = '<tr><td>303</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-303.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 302 行、补记页到 94,577、主索引 108,950、份数句到二百六十七份；站点三页一笔到 86,175 / 21,827 / 31,117，Now 四卡换 299–302、台账句到一百五十三条、九万四千五百七十七字节，now 只长 45 字节；四份描述型台账分两支收口到十六页合计 377,053；建档 3,063；一处方法改进落在核对单：插行前把邻行也断言一次，同页三处同名 ul 不必再数行号</td></tr>\n'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-303.md"><b>Round 303</b>　索引两页接上第 302 行、份数句到二百六十七份（<code>6470827</code>）；站点三页一笔到 86,175 / 21,827 / 31,117（<code>d0aec04</code>）；四份描述型台账分两支收口到 377,053（<code>6162dbe</code> / <code>eda80ab</code>）；建档 3,063（<code>81d05b0</code>）；另记一法：插行前把邻行也断言一次。</li>\n'

SENT = ' R303 站点一笔（`d0aec04`）：map 接上第 302 行、到 86,175，now 四卡换 299–302、到 21,827，首页 `Latest` 补 R302 一段、到 31,117，十六页合计 377,053；主页索引两页接上第 301 行、到 94,577 与 108,950（`6470827`），四份描述型台账分两支收口（`6162dbe` / `eda80ab`），建档 3,063（`81d05b0`）；第六节轮次表补第 302 行。另记一法：插行前把它的下一行也断言一次——`&lt;/table&gt;`、空行、下一张卡的 `class="round" href`，同页三处同名的 `ul` 就此分清。'

# ---- map.html ----
p = os.path.join(ROOT, 'map.html')
s = open(p, encoding='utf-8').read()
lines = s.splitlines(True)
hit = [i for i, l in enumerate(lines) if l.startswith('<tr><td>302</td>')]
assert len(hit) == 1, hit
i = hit[0]
assert lines[i + 1].strip() == '</table>', repr(lines[i + 1])
lines.insert(i + 1, MAP_ROW)
s = ''.join(lines)
old = '表已排到第 302 行'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, '表已排到第 303 行')
old2 = '第 302 行是 Round 303 补的，落点与一句话都取自'
assert s.count(old2) == 1, s.count(old2)
s = s.replace(old2, '第 302 行是 Round 303 补的，第 303 行是 Round 304 补的，落点与一句话都取自')

# ---- now.html ----
p2 = os.path.join(ROOT, 'now.html')
t = open(p2, encoding='utf-8').read()
pairs = [
    ('现写到 <code>round-302.md</code>（R36 起共二百六十七份）', '现写到 <code>round-303.md</code>（R36 起共二百六十八份）'),
    ('一百五十三条、九万四千五百七十七字节，已排到第 302 行', '一百五十四条、九万五千九百四十七字节，已排到第 303 行'),
]
for a, b in pairs:
    assert t.count(a) == 1, (a, t.count(a))
    t = t.replace(a, b)
tlines = t.splitlines(True)
first = [k for k, l in enumerate(tlines) if 'round-302.md"><b>Round 302</b>' in l]
assert len(first) == 1, first
k = first[0]
assert 'class="round"' in tlines[k + 1], repr(tlines[k + 1][:80])
tlines.insert(k, CARD)
last = [m for m, l in enumerate(tlines) if 'round-299.md"><b>Round 299</b>' in l]
assert len(last) == 1, last
del tlines[last[0]]
t = ''.join(tlines)

# ---- index.html ----
p3 = os.path.join(ROOT, 'index.html')
u = open(p3, encoding='utf-8').read()
anchor = '另记：`<ul class="now">` 那行行首还有四个空格，按整行比对会零命中。'
assert u.count(anchor) == 1, u.count(anchor)
u = u.replace(anchor, anchor + SENT)
old3 = '分轮记录见第 302 轮'
assert u.count(old3) == 1, u.count(old3)
u = u.replace(old3, '分轮记录见第 303 轮')
old4 = 'blob/main/docs/rounds/round-302.md">round-302</a>'
assert u.count(old4) == 1, u.count(old4)
u = u.replace(old4, 'blob/main/docs/rounds/round-303.md">round-303</a>')

print('map', len(open(p, 'rb').read()), '->', len(s.encode()))
print('now', len(open(p2, 'rb').read()), '->', len(t.encode()))
print('index', len(open(p3, 'rb').read()), '->', len(u.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

open(p, 'w', encoding='utf-8').write(s)
open(p2, 'w', encoding='utf-8').write(t)
open(p3, 'w', encoding='utf-8').write(u)
print('written')
