import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ROW300 = (
    '<tr><td>300</td><td><code>docs/rounds/three-hundred.md</code>、<code>docs/rounds/index-tail.md</code>、'
    '<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-300.md</code>、'
    '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>'
    '整百这一轮另收一页 three-hundred、将三百轮的份数、页面与四条判据收在一处（3,332）；索引两页接上第 299 行、'
    '补记页到 90,316、主索引 106,118、份数句到二百六十四份；站点三页一笔到 83,410 / 21,733 / 29,811，'
    'Now 四卡换 296–299、台账句到一百五十行、九万零三百一十六字节，now 又短 131 字节；'
    '四份描述型台账分两支收口到十六页合计 372,888；建档 3,284</td></tr>'
)

CARD300 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-300.md">'
    '<b>Round 300</b>　整百这一轮另收一页 <code>three-hundred.md</code>（<code>458aa91</code>）；'
    '索引两页接上第 299 行、份数句到二百六十四份（<code>0364760</code>）；'
    '站点三页一笔到 83,410 / 21,733 / 29,811（<code>b4532da</code>）；'
    '四份描述型台账分两支收口到 372,888（<code>b8d7c9a</code> / <code>31f4b44</code>）；'
    '建档 3,284（<code>a0a3be4</code>）。</li>'
)

SENT = (
    'R300 站点一笔（`b4532da`）：map 接上第 299 行、到 83,410，now 四卡换 296–299、到 21,733，'
    '首页 `Latest` 补 R299 一段、到 29,811，十六页合计 372,888；主页四份描述型台账分两支收口'
    '（`b8d7c9a` / `31f4b44`），建档 3,284（`a0a3be4`）；第六节轮次表补第 299 行。'
)


def read(p):
    with open(os.path.join(ROOT, p), 'rb') as f:
        return f.read().decode('utf-8')


def out(p, s):
    if os.environ.get('DRY'):
        print('%s %d' % (p, len(s.encode('utf-8'))))
        return
    with open(os.path.join(ROOT, p), 'wb') as f:
        f.write(s.encode('utf-8'))


# ---- map.html ----
m = read('map.html')
L = m.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('<tr><td>299</td><td>')]
assert len(i) == 1, i
assert L[i[0] + 1].startswith('    </table>'), repr(L[i[0] + 1][:20])
L.insert(i[0] + 1, ROW300)
assert L[i[0] + 3].startswith('    <p style="margin-top:14px">表已排到第 299 行'), repr(L[i[0] + 3][:60])
L[i[0] + 3] = L[i[0] + 3].replace('表已排到第 299 行', '表已排到第 300 行')
assert L[i[0] + 3].count('第 299 行是 Round 300 补的，落点与一句话都取自') == 1
L[i[0] + 3] = L[i[0] + 3].replace(
    '第 299 行是 Round 300 补的，落点与一句话都取自',
    '第 299 行是 Round 300 补的，第 300 行是 Round 301 补的，落点与一句话都取自')
m2 = '\n'.join(L)
assert m2.count('<tr><td>300</td><td>') == 1
assert m2.count('表已排到第 300 行') == 1
out('map.html', m2)

# ---- now.html ----
n = read('now.html')
assert n.count('<code>round-299.md</code>（R36 起共二百六十四份）') == 1
assert n.count('一百五十行、九万零三百一十六字节，已排到第 299 行') == 1
n = n.replace('<code>round-299.md</code>（R36 起共二百六十四份）',
              '<code>round-300.md</code>（R36 起共二百六十五份）')
n = n.replace('一百五十行、九万零三百一十六字节，已排到第 299 行',
              '一百五十一条、九万一千七百九十五字节，已排到第 300 行')
N = n.split('\n')
u = [k for k, l in enumerate(N) if l.strip() == '<ul class="now">' and k + 1 < len(N) and 'class="round" href' in N[k + 1]]
assert len(u) == 1, u
cards = [k for k, l in enumerate(N) if 'class="round" href' in l]
assert len(cards) == 4, cards
assert N[cards[0]].startswith('<li>')
N.insert(u[0] + 1, CARD300)
N2 = N
drop = [k for k, l in enumerate(N2) if 'round-296.md' in l]
assert len(drop) == 1, drop
del N2[drop[0]]
n2 = '\n'.join(N2)
assert n2.count('class="round" href') == 4
assert n2.count('round-296.md') == 0
assert n2.count('<b>Round 300</b>') == 1 and n2.count('<b>Round 297</b>') == 1
out('now.html', n2)

# ---- index.html ----
x = read('index.html')
ANCHOR = ('R300 将三百轮的截面收进一页 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/three-hundred.md">'
          'three-hundred</a>（`458aa91`），主索引份数句到二百六十四份、补记页到 90,316（`0364760`）。')
assert x.count(ANCHOR) == 1
x = x.replace(ANCHOR, ANCHOR + SENT)
assert x.count('分轮记录见第 299 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-299.md">round-299</a>。') == 1
x = x.replace('分轮记录见第 299 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-299.md">round-299</a>。',
              '分轮记录见第 300 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-300.md">round-300</a>。')
assert x.count('R300 站点一笔（`b4532da`）') == 1
assert x.count('分轮记录见第 300 轮') == 1
out('index.html', x)
