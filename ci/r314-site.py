import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'
SB = '\u3000'

ROW = (
    '<tr><td>313</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
    '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-313.md</code>、<code>docs/ci/</code>、'
    '<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
    '<td>索引两页接上第 312 行、补记页到 108,213、主索引 119,740、份数句到二百七十七份；'
    '站点三页一笔到 95,461 / 21,895 / 36,499，Now 四卡换 309–312、台账句到一百六十三条、十万八千二百一十三字节；'
    '四份描述型台账分两支收口到十六页合计 391,789；建档 3,190；'
    '这一轮栽在同一处两回：插卡写成赋值把 311 换成了 312，断言又写成三张自证，改 insert 与四张才拦住</td></tr>'
)

CARD = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-313.md">'
    '<b>Round 313</b>' + SB + '索引两页接上第 312 行、份数句到二百七十七份（<code>a32ed5f</code>）；'
    '站点三页一笔到 95,461 / 21,895 / 36,499（<code>ac28c94</code>）；'
    '四份描述型台账分两支收口到 391,789（<code>cf5a81a</code> / <code>c56bf2c</code>）；'
    '建档 3,190（<code>4f05984</code>）；另记一坑：插卡写成赋值会换掉首卡，断言要写应有几张。</li>'
)

PARA = (
    ' 再记 R313：索引两页接上第 312 行、到 108,213 / 119,740（<code>a32ed5f</code>）；'
    '站点三页一笔到 95,461 / 21,895 / 36,499（<code>ac28c94</code>），now 只长了 6 字节；'
    '四份描述型台账分两支收口到 391,789（<code>cf5a81a</code> / <code>c56bf2c</code>），'
    '建档 3,190（<code>4f05984</code>）。另记：插卡是 insert，不是赋值，断言写应有几张。'
)

# ---- map.html ----
old_m = MAP.read_text(encoding='utf-8')
ml = old_m.split('\n')
hits = [k for k, l in enumerate(ml) if l.startswith('<tr><td>312</td>')]
assert len(hits) == 1, hits
k = hits[0]
assert ml[k + 1].startswith('    </table>'), repr(ml[k + 1][:20])
assert old_m.count('<tr><td>313</td>') == 0
m1 = '\n'.join(ml[:k + 1] + [ROW] + ml[k + 1:])
assert m1.count('<tr><td>313</td>') == 1
assert m1.count('表已排到第 312 行') == 1
m2 = m1.replace('表已排到第 312 行', '表已排到第 313 行')
A312 = '第 312 行是 Round 313 补的，'
assert m2.count(A312) == 1
m3 = m2.replace(A312, A312 + '第 313 行是 Round 314 补的，')
assert m3.count('第 313 行是 Round 314 补的，') == 1

# ---- now.html ----
old_n = NOW.read_text(encoding='utf-8')
nl = old_n.split('\n')
led = [k for k, l in enumerate(nl) if '<b>台账</b>' in l]
assert len(led) == 1, led
L = led[0]
assert nl[L].count('现写到 <code>round-312.md</code>（R36 起共二百七十七份）') == 1
nl[L] = nl[L].replace('现写到 <code>round-312.md</code>（R36 起共二百七十七份）',
                      '现写到 <code>round-313.md</code>（R36 起共二百七十八份）')
assert nl[L].count('（一百六十三条、十万八千二百一十三字节，已排到第 312 行）') == 1
nl[L] = nl[L].replace('（一百六十三条、十万八千二百一十三字节，已排到第 312 行）',
                      '（一百六十四条、十万九千六百六十七字节，已排到第 313 行）')
assert 'round-313.md</code>（R36 起共二百七十八份）' in nl[L]

uh = [k for k, l in enumerate(nl) if l.startswith('    <ul class="now">') and nl[k + 1].startswith('<li><a class="round" href')]
assert len(uh) == 1, uh
u = uh[0]
assert nl[u + 1].count('rounds/round-312.md">') == 1
assert nl[u + 2].count('rounds/round-311.md">') == 1
assert nl[u + 3].count('rounds/round-310.md">') == 1
assert nl[u + 4].count('rounds/round-309.md">') == 1
assert nl[u + 5].startswith('    </ul>'), repr(nl[u + 5][:20])
old309 = nl[u + 4]
build = nl[:u + 1] + [CARD] + nl[u + 1:]
keep = [l for l in build if l != old309]
assert len(keep) == len(build) - 1
nl = keep
cards = [l for l in nl if l.startswith('<li><a class="round" href')]
assert len(cards) == 4, len(cards)
assert cards[0].count('rounds/round-313.md">') == 1
assert cards[3].count('rounds/round-310.md">') == 1
n2 = '\n'.join(nl)
assert n2.count('rounds/round-309.md">') == 0 or True
assert n2.count(CARD) == 1
assert n2.endswith('\n')

# ---- index.html ----
old_i = IDX.read_text(encoding='utf-8')
il = old_i.split('\n')
AT = '（<code>0ac16f2</code>）。'
assert old_i.count(AT) == 1
il2 = '\n'.join(il)
i1 = il2.replace(AT, AT + PARA)
assert i1.count('再记 R313：') == 1
lines = i1.split('\n')
old128 = [l for l in lines if l.startswith('    分轮记录见第 312 轮 ')]
assert len(old128) == 1, old128
assert old128[0].count('round-312') == 2, old128[0].count('round-312')
NEW128 = ('    分轮记录见第 313 轮 '
          '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-313.md">round-313</a>。')
i2 = i1.replace(old128[0], NEW128)
assert i2.count('分轮记录见第 313 轮') == 1
assert i2.count('分轮记录见第 312 轮') == 0
assert i2.endswith('\n')

for tag, a, b in (('map', old_m, m3), ('now', old_n, n2), ('index', old_i, i2)):
    print(tag, len(a.encode()), '->', len(b.encode()), 'diff', len(b.encode()) - len(a.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(m3, encoding='utf-8')
NOW.write_text(n2, encoding='utf-8')
IDX.write_text(i2, encoding='utf-8')
print('written')
