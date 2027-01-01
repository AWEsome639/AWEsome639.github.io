import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if os.environ.get('DRY'):
    print('dry ok')
    sys.exit(0)

SB = '\u3000'
BASE = 'https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'

MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

m = MAP.read_text(encoding='utf-8')
L = m.split('\n')
assert m.count('<table') == 4 and m.count('</table>') == 4

ROW = (
    '<tr><td>322</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/round-322.md</code>、<code>docs/ci/</code>、<code>map.html</code>、'
    '<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 321 行、补记页到 121,402、'
    '主索引 130,517、份数句到二百八十七份；站点三页一笔到 105,579 / 21,785 / 40,963，'
    'Now 四卡换 318–321、台账句到一百七十二条、十二万一千四百零二字节；'
    '四份描述型台账分两支收口到十六页合计 406,327；建档 2,878；'
    '两段表后句连着第三轮一起推（322 与 321），差一轮的缺口照旧挂着</td></tr>'
)
hits = [k for k, l in enumerate(L) if l.startswith('<tr><td>321</td><td>')]
assert len(hits) == 1, hits
k = hits[0]
assert L[k + 1] == '    </table>', repr(L[k + 1])
assert m.count('<tr><td>322</td>') == 0
L.insert(k + 1, ROW)
assert L[k + 2] == '    </table>'

p1 = [i for i, l in enumerate(L) if l.lstrip().startswith('<p style="margin-top:14px">表已排到第 321 行')]
p2 = [i for i, l in enumerate(L) if l.lstrip().startswith('<p style="margin-top:14px">表已排到第 320 行')]
assert len(p1) == 1 and len(p2) == 1, (p1, p2)
i1, i2 = p1[0], p2[0]
assert L[i1].count('第 321 行是 Round 322 补的，落点与') == 1
assert L[i2].count('第 320 行是 Round 321 补的，落点与') == 1
L[i1] = L[i1].replace('表已排到第 321 行', '表已排到第 322 行', 1)
L[i1] = L[i1].replace('，第 321 行是 Round 322 补的，落点与', '，第 321 行是 Round 322 补的，第 322 行是 Round 323 补的，落点与', 1)
L[i2] = L[i2].replace('表已排到第 320 行', '表已排到第 321 行', 1)
L[i2] = L[i2].replace('，第 320 行是 Round 321 补的，落点与', '，第 320 行是 Round 321 补的，第 321 行是 Round 322 补的，落点与', 1)
out = '\n'.join(L)
assert out.count('表已排到第 322 行') == 1
assert out.count('表已排到第 321 行') == 1
MAP.write_text(out, encoding='utf-8')

n = NOW.read_text(encoding='utf-8')
N = n.split('\n')
led = [i for i, l in enumerate(N) if l.startswith('      <li><b>台账</b><span>')]
assert len(led) == 1, led
li = led[0]
assert N[li].count('round-321.md') == 1 and N[li].count('二百八十六份') == 1
assert N[li].count('一百七十二条、十二万一千四百零二字节，已排到第 321 行') == 1
N[li] = N[li].replace('round-321.md', 'round-322.md', 1)
N[li] = N[li].replace('二百八十六份', '二百八十七份', 1)
N[li] = N[li].replace('一百七十二条、十二万一千四百零二字节，已排到第 321 行', '一百七十三条、十二万二千七百七十七字节，已排到第 322 行', 1)

CARD = (
    '<li><a class="round" href="' + BASE + 'round-322.md"><b>Round 322</b>' + SB +
    '索引两页接上第 321 行、份数句到二百八十七份（<code>a24e813</code>）；'
    '站点三页一笔到 105,579 / 21,785 / 40,963（<code>a6b5bad</code>）；'
    '四份描述型台账分两支收口到 406,327（<code>79bd55a</code> / <code>66fd829</code>）；'
    '建档 2,878（<code>27bbc94</code>）；两段表后句连着第三轮一起推。</li>'
)
cards = [i for i, l in enumerate(N) if l.startswith('<li><a class="round" href="')]
assert len(cards) == 4, cards
assert N[cards[0]].startswith('<li><a class="round" href="' + BASE + 'round-321.md"><b>Round 321</b>')
assert N[cards[3]].startswith('<li><a class="round" href="' + BASE + 'round-318.md"><b>Round 318</b>')
N.insert(cards[0], CARD)
old = [i for i, l in enumerate(N) if l.startswith('<li><a class="round" href="' + BASE + 'round-318.md">')]
assert len(old) == 1, old
del N[old[0]]
left = [l for l in N if l.startswith('<li><a class="round" href="')]
assert len(left) == 4
assert [x.split('rounds/')[1][:9] for x in left] == ['round-322', 'round-321', 'round-320', 'round-319']
outn = '\n'.join(N)
assert outn.count('class="round" href') == 4
NOW.write_text(outn, encoding='utf-8')

h = IDX.read_text(encoding='utf-8')
H = h.split('\n')
lat = [i for i, l in enumerate(H) if l.startswith('    <b>Latest:</b> ')]
assert len(lat) == 1, lat
j = lat[0]
assert H[j].rstrip().endswith('看着倒像已经补上了。')
SEG = (
    ' Round 322 六笔数据（其中两笔是同一路径的 `ci:` 重推，不算数据），次序照旧：'
    '索引两页到 121,402 / 130,517（<code>a24e813</code>）；站点三页一笔到 105,579 / 21,785 / 40,963'
    '（<code>a6b5bad</code>），map 这一轮长了八百九十四字节、now 连着六轮往短里走；'
    '四份描述型台账分两支收口到 406,327（<code>79bd55a</code> / <code>66fd829</code>），建档 2,878'
    '（<code>27bbc94</code>）。另记：同一个号在一轮里能有两种意思——补记页的「第 N 行」记的是那一轮做过什么，'
    '这里表后的「第 N 行」记的是哪一轮把它补上的，改之前得先问是哪一个。'
)
H[j] = H[j].rstrip() + SEG
k2 = [i for i, l in enumerate(H) if l.strip().startswith('分轮记录见第 321 轮')]
assert len(k2) == 1, k2
a = k2[0]
assert H[a].count('321') == 3, H[a].count('321')
H[a] = ('    分轮记录见第 322 轮 <a href="' + BASE + 'round-322.md">round-322</a>。')
outh = '\n'.join(H)
assert outh.count('round-322') == 2
IDX.write_text(outh, encoding='utf-8')

print('map', len(out.encode()), 'now', len(outn.encode()), 'index', len(outh.encode()))
