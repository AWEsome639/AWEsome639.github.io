import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRY = os.environ.get('DRY')

MP = ROOT / 'map.html'
NW = ROOT / 'now.html'
IX = ROOT / 'index.html'

ROW = '<tr><td>325</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-325.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 324 行、补记页到 125,457、主索引 134,607、份数句到二百九十份；站点三页一笔到 108,276 / 21,786 / 43,074，Now 四卡换 324–321、台账句到一百七十五条、十二万五千四百五十七字节；四份描述型台账分两支收口到十六页合计 410,136；建档 3,206；两段表后句连着第六轮一起推（325 与 324），差一轮的缺口照旧挂着</td></tr>'

TAIL1 = '第 325 行是 Round 326 补的，'
TAIL2 = '第 324 行是 Round 325 补的，'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-325.md"><b>Round 325</b>\u3000索引两页接上第 324 行、份数句到二百九十份（<code>2922e92</code>）；站点三页一笔到 108,276 / 21,786 / 43,074（<code>b88bf66</code>）；四份描述型台账分两支收口到 410,136（<code>3994961</code> / <code>d3a5cae</code>）；建档 3,206（<code>9e1387e</code>）；「扫描」抄成了「扇描」，只有 <code>cmp</code> 抓得到。</li>'

LATEST = ' Round 325 五笔、两仓：索引两页接上第 324 行，站点三页一笔推到 108,276 / 21,786 / 43,074（<code>b88bf66</code>），四份台账收口到 410,136（<code>3994961</code> / <code>d3a5cae</code>），建档 3,206（<code>9e1387e</code>）；十六页首破四十一万。另记：这一轮头一个坑是把上一轮按字数记的 845 当字节写进断言，真值 1344；第二个是「扫描」抄成「扇描」，两字同为三字节，<code>wc -c</code> 一模一样，只有 <code>cmp</code> 抓到第 1206 字节。'

mt = MP.read_text()
assert mt.count('<table') == 4 and mt.count('</table>') == 4
M = mt.split('\n')
assert M[501].startswith('<tr><td>324</td>'), M[501][:30]
assert M[502] == '    </table>'
M.insert(502, ROW)
j = [i for i, x in enumerate(M) if x.startswith('    <p style="margin-top:14px">表已排到第 324 行')]
k = [i for i, x in enumerate(M) if x.startswith('    <p style="margin-top:14px">表已排到第 323 行')]
assert len(j) == 1 and len(k) == 1, (j, k)
p1, p2 = j[0], k[0]
assert M[p1].count('第 324 行是 Round 325 补的，') == 1
assert M[p2].count('第 323 行是 Round 324 补的，') == 1
assert M[p1].count('表已排到第 324 行') == 1
assert M[p2].count('表已排到第 323 行') == 1
M[p1] = M[p1].replace('表已排到第 324 行', '表已排到第 325 行').replace('第 324 行是 Round 325 补的，', '第 324 行是 Round 325 补的，' + TAIL1)
M[p2] = M[p2].replace('表已排到第 323 行', '表已排到第 324 行').replace('第 323 行是 Round 324 补的，', '第 323 行是 Round 324 补的，' + TAIL2)
mt2 = '\n'.join(M)
assert mt2.count('<table') == 4 and mt2.count('</table>') == 4
assert mt2.count('表已排到第 325 行') == 1
assert mt2.count('表已排到第 324 行') == 1
assert mt2.count('<tr><td>325</td>') == 1
assert mt2.count('第 325 行是 Round 326 补的，') == 1

nt = NW.read_text()
N = nt.split('\n')
assert N[105] == '    <ul class="now">'
assert N[106].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-324.md">')
assert N[109].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-321.md">')
assert N[110] == '    </ul>'
assert len(N[95].encode()) == 409
old95 = N[95]
N[95] = old95.replace('round-324.md', 'round-325.md').replace('共二百八十九份', '共二百九十份').replace('一百七十五条', '一百七十六条').replace('十二万五千四百五十七字节', '十二万六千八百一十四字节').replace('第 324 行', '第 325 行')
assert N[95] != old95
assert 'round-325.md' in N[95] and '二百九十份' in N[95]
N.insert(106, CARD)
assert N[107].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-324.md">')
drop = [i for i, x in enumerate(N) if x.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-321.md">')]
assert len(drop) == 1, drop
del N[drop[0]]
cards = [x for x in N if x.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-')]
assert len(cards) == 4, len(cards)
order = [x.split('rounds/')[1][:9] for x in cards]
assert order == ['round-325', 'round-324', 'round-323', 'round-322'], order
nt2 = '\n'.join(N)
assert nt2.count('class="round" href') == 4

it = IX.read_text()
I = it.split('\n')
li = [i for i, x in enumerate(I) if x.startswith('    <b>Latest:</b> ')]
assert len(li) == 1, li
li = li[0]
assert I[li].endswith('要对同一张单子。'), I[li][-30:]
I[li] = I[li] + LATEST
lj = [i for i, x in enumerate(I) if x.startswith('    分轮记录见第 324 轮 ')]
assert len(lj) == 1, lj
lj = lj[0]
assert I[lj].count('round-324') == 2
I[lj] = I[lj].replace('第 324 轮', '第 325 轮').replace('round-324', 'round-325')
it2 = '\n'.join(I)
assert it2.count('round-324') == 0 and it2.count('round-325') == 2

if DRY:
    print('dry ok', len(ROW.encode()), len(CARD.encode()), len(LATEST.encode()))
    sys.exit(0)

MP.write_text(mt2)
NW.write_text(nt2)
IX.write_text(it2)
print('written', len(mt2.encode()), len(nt2.encode()), len(it2.encode()))
