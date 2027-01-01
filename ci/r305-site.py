import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

ROW = '<tr><td>304</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-304.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 303 行、补记页到 95,947、主索引 109,994、份数句到二百六十八份；站点三页一笔到 87,082 / 21,878 / 31,683，Now 四卡换 300–303、台账句到一百五十四条、九万五千九百四十七字节；四份描述型台账分两支收口到十六页合计 378,577；建档 2,901；两处错落在核对单：载荷回执比本地少三字节，差的是一枚全角空格，此后改写为转义；表后句里先写的估数按落库实测改，另推一支四百零一字节的补丁只换那一短句</td></tr>'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-304.md"><b>Round 304</b>\u3000索引两页接上第 303 行、份数句到二百六十八份（<code>e1b6771</code>）；站点三页一笔到 87,082 / 21,878 / 31,683（<code>5d896f4</code>）；四份描述型台账分两支收口到 378,577（<code>2e73145</code> / <code>0455f6b</code>）；建档 2,901（<code>a27ebd9</code>）；另记一错：载荷字节先 `cmp` 再挂 runner。</li>'

EXP = ' R304 站点一笔（`5d896f4`）：map 接上第 303 行、到 87,082，now 四卡换 300–303、到 21,878，首页 `Latest` 补 R303 一段、到 31,683，十六页合计 378,577；主页索引两页接上第 302 行、到 95,947 与 109,994（`e1b6771`），四份描述型台账分两支收口（`2e73145` / `0455f6b`），建档 2,901（`a27ebd9`）；第六节轮次表补第 303 行。另记：载荷推上去的字节与本地不等时，先 `cmp` 再挂 runner——差的常是一枚全角空格，三字节对一字节。'


def rep(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)


def ins_after(lines, anchor, new, nxt=None):
    idx = [i for i, l in enumerate(lines) if l.startswith(anchor)]
    assert len(idx) == 1, (anchor, len(idx))
    i = idx[0]
    if nxt is not None:
        assert lines[i + 1] == nxt, (anchor, repr(lines[i + 1]))
    lines.insert(i + 1, new)
    return lines


# map.html
p = os.path.join(ROOT, 'map.html')
s = open(p, encoding='utf-8').read()
L = s.split('\n')
L = ins_after(L, '<tr><td>303</td>', ROW, '    </table>')
s2 = '\n'.join(L)
s2 = rep(s2, '表已排到第 303 行', '表已排到第 304 行')
s2 = rep(s2, '第 303 行是 Round 304 补的，落点', '第 303 行是 Round 304 补的，第 304 行是 Round 305 补的，落点')

# now.html
p2 = os.path.join(ROOT, 'now.html')
n = open(p2, encoding='utf-8').read()
n2 = rep(n, '<code>round-303.md</code>（R36 起共二百六十八份）', '<code>round-304.md</code>（R36 起共二百六十九份）')
n2 = rep(n2, '一百五十四条、九万五千九百四十七字节，已排到第 303 行', '一百五十五条、九万七千二百七十六字节，已排到第 304 行')
L2 = n2.split('\n')
L2 = ins_after(L2, '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-303.md">', CARD)
drop = [i for i, l in enumerate(L2) if l.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-300.md">')]
assert len(drop) == 1, len(drop)
del L2[drop[0]]
n2 = '\n'.join(L2)

# index.html
p3 = os.path.join(ROOT, 'index.html')
x = open(p3, encoding='utf-8').read()
x2 = rep(x, '同页三处同名的 `ul` 就此分清。', '同页三处同名的 `ul` 就此分清。' + EXP)
x2 = rep(x2, '分轮记录见第 303 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-303.md">round-303</a>。', '分轮记录见第 304 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-304.md">round-304</a>。')

if os.environ.get('DRY'):
    for tag, a, b in (('map', s, s2), ('now', n, n2), ('index', x, x2)):
        print(tag, len(a.encode()), '->', len(b.encode()))
    sys.exit(0)

open(p, 'w', encoding='utf-8').write(s2)
open(p2, 'w', encoding='utf-8').write(n2)
open(p3, 'w', encoding='utf-8').write(x2)
print('done')
