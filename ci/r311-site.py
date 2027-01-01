import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
M = ROOT / 'map.html'
N = ROOT / 'now.html'
I = ROOT / 'index.html'

SB = '\u3000'

TROW = (
    '<tr><td>310</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/round-310.md</code>、<code>docs/ci/</code>、<code>map.html</code>、'
    '<code>now.html</code>、<code>index.html</code></td><td>'
    '索引两页接上第 309 行、补记页到 104,052、主索引 116,716、份数句到二百七十四份；'
    '站点三页一笔到 92,762 / 21,832 / 35,092，Now 四卡换 306–309、台账句到一百六十条、'
    '十万四千零五十二字节，now 长了 9 字节；四份描述型台账分两支收口到十六页合计 387,620；'
    '建档 3,052；这一轮逮住一处顺序坑：干跑的出口写在写盘之后，跑一遍自己就把两页改了</td></tr>'
)

CARD310 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-310.md">'
    '<b>Round 310</b>' + SB + '索引两页接上第 309 行、份数句到二百七十四份（<code>a5705b8</code>）；'
    '站点三页一笔到 92,762 / 21,832 / 35,092（<code>d531880</code>）；'
    '四份描述型台账分两支收口到 387,620（<code>c123253</code> / <code>5ab7ebd</code>）；'
    '建档 3,052（<code>b0f3463</code>）；另记一法：干跑的出口写在写盘之前。</li>'
)

SEG310 = (
    ' R310 站点一笔（<code>d531880</code>）：map 接上第 309 行、到 92,762，'
    'now 四卡换 306–309、到 21,832，首页 <code>Latest</code> 补 R309 一段、到 35,092，十六页合计 387,620；'
    '主页索引两页接上第 309 行、到 104,052 与 116,716（<code>a5705b8</code>），'
    '四份描述型台账分两支收口（<code>c123253</code> / <code>5ab7ebd</code>），建档 3,052（<code>b0f3463</code>）；'
    '第六节轮次表补第 309 行。'
    '另记：干跑的出口要写在写盘之前——写在后面，干跑自己就把文件改了。'
)

# ---- map.html ----
m = M.read_text(encoding='utf-8')
L = m.split('\n')
assert len([i for i, l in enumerate(L) if l.startswith('<tr><td>309</td>')]) == 1
i = [k for k, l in enumerate(L) if l.startswith('<tr><td>309</td>')][0]
assert L[i + 1][:13] == '    </table>'
L.insert(i + 1, TROW)
m2 = '\n'.join(L)
assert m2.count('表已排到第 309 行') == 1
m2 = m2.replace('表已排到第 309 行', '表已排到第 310 行')
assert m2.count('第 309 行是 Round 310 补的') == 1
m2 = m2.replace('第 309 行是 Round 310 补的', '第 309 行是 Round 310 补的，第 310 行是 Round 311 补的')

# ---- now.html ----
n = N.read_text(encoding='utf-8')
assert n.count('现写到 <code>round-309.md</code>（R36 起共二百七十四份）') == 1
n = n.replace('现写到 <code>round-309.md</code>（R36 起共二百七十四份）',
              '现写到 <code>round-310.md</code>（R36 起共二百七十五份）')
assert n.count('（一百六十条、十万四千零五十二字节，已排到第 309 行）') == 1
n = n.replace('（一百六十条、十万四千零五十二字节，已排到第 309 行）',
              '（一百六十一条、十万五千三百九十五字节，已排到第 310 行）')

L = n.split('\n')
k = [idx for idx, l in enumerate(L) if 'round-306.md' in l]
assert len(k) == 1
before = len(L)
L = [l for l in L if 'round-306.md' not in l]
assert len(L) == before - 1

cand = [idx for idx, l in enumerate(L) if l == '    <ul class="now">']
assert len(cand) == 3
pick = [idx for idx in cand if 'class="round" href' in L[idx + 1]]
assert len(pick) == 1
p = pick[0]
assert L[p + 1].startswith('<li><a class="round" href=') and 'round-309.md' in L[p + 1]
L.insert(p + 1, CARD310)
n2 = '\n'.join(L)

# ---- index.html ----
t = I.read_text(encoding='utf-8')
assert t.count('断言得说清站在删前还是删后。') == 1
t = t.replace('断言得说清站在删前还是删后。',
              '断言得说清站在删前还是删后。' + SEG310)
old128 = ('    分轮记录见第 309 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
          'round-309.md">round-309</a>。')
assert t.count(old128) == 1
new128 = ('    分轮记录见第 310 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
          'round-310.md">round-310</a>。')
t2 = t.replace(old128, new128)

print('map', len(m2.encode('utf-8')), 'now', len(n2.encode('utf-8')), 'index', len(t2.encode('utf-8')))

if os.environ.get('DRY'):
    print('dry ok')
    sys.exit(0)

M.write_text(m2, encoding='utf-8')
N.write_text(n2, encoding='utf-8')
I.write_text(t2, encoding='utf-8')
print('written')
