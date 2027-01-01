import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dry = os.environ.get('DRY')
BASE = 'https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'

ROW = '<tr><td>306</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-306.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 305 行、补记页到 98,618、主索引 112,287、份数句到二百七十份；站点三页一笔到 89,012 / 21,807 / 32,808，Now 四卡换 302–305 并将 303 与 304 两行的次序摆正、台账句到一百五十六条、九万八千六百一十八字节，now 反而又短了 38 字节；四份描述型台账分两支收口到十六页合计 381,561；建档 2,828；三处错落在核对单：断言切片只有八字节、判据按结构分别定、计数不能一律要求为一</td></tr>'

CARD = '<li><a class="round" href="' + BASE + 'round-306.md"><b>Round 306</b>\u3000索引两页接上第 305 行、份数句到二百七十份（<code>1d3b9f7</code>）；站点三页一笔到 89,012 / 21,807 / 32,808（<code>0aab5ae</code>）；四份描述型台账分两支收口到 381,561（<code>51f0433</code> / <code>03d50c0</code>）；建档 2,828（<code>eec8dc6</code>）；另记一法：断言按结构分别定。</li>'

LATEST = ' R306 站点一笔（`0aab5ae`）：map 接上第 305 行、到 89,012，now 四卡换 302–305 并将 303 与 304 两行的次序摆正、到 21,807，首页 `Latest` 补 R305 一段、到 32,808，十六页合计 381,561；主页索引两页接上第 305 行、到 98,618 与 112,287（`1d3b9f7`），四份描述型台账分两支收口（`51f0433` / `03d50c0`），建档 2,828（`eec8dc6`）；第六节轮次表补第 305 行。另记：断言也讲形状——切片不够长，读回 `    </ta` 与整串比必不等；`<b>Round N</b>` 与 `<li>` 同在一行，「判据在下一行」不是处处适用；页里本就两处同名，计数不能一律要求为一。'

def fix(path, fn):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    t = fn(s)
    if dry:
        print(path, len(t.encode()))
        return None
    open(p, 'w', encoding='utf-8').write(t)
    return t

def ls(s, head):
    for i, l in enumerate(s.split('\n')):
        if l.startswith(head):
            return i
    raise AssertionError('no line ' + head)

def mapf(s):
    L = s.split('\n')
    i = ls(s, '<tr><td>305</td>')
    assert s.count('<tr><td>305</td>') == 1
    assert L[i + 1].startswith('    </table>')
    L.insert(i + 1, ROW)
    s = '\n'.join(L)
    assert s.count('表已排到第 305 行') == 1
    s = s.replace('表已排到第 305 行', '表已排到第 306 行')
    old = '第 305 行是 Round 306 补的，落点与一句话'
    assert s.count(old) == 1
    s = s.replace(old, '第 305 行是 Round 306 补的，第 306 行是 Round 307 补的，落点与一句话')
    return s

def nowf(s):
    a = '现写到 <code>round-305.md</code>（R36 起共二百七十份）'
    assert s.count(a) == 1
    s = s.replace(a, '现写到 <code>round-306.md</code>（R36 起共二百七十一份）')
    b = '一百五十六条、九万八千六百一十八字节，已排到第 305 行'
    assert s.count(b) == 1
    s = s.replace(b, '一百五十七条、十万零五十三字节，已排到第 306 行')
    c = BASE + 'round-305.md"><b>Round 305</b>'
    assert s.count(c) == 1
    L = s.split('\n')
    j = -1
    for i, l in enumerate(L):
        if c in l:
            j = i
            break
    assert j > 0 and L[j].startswith('<li><a class="round"')
    L.insert(j, CARD)
    s = '\n'.join(L)
    d = BASE + 'round-302.md"><b>Round 302</b>'
    assert s.count(d) == 1
    L = s.split('\n')
    keep = [l for l in L if d not in l]
    assert len(keep) == len(L) - 1
    return '\n'.join(keep)

def idx(s):
    a = '分轮记录见第 305 轮 <a href="' + BASE + 'round-305.md">round-305</a>。'
    assert s.count(a) == 1
    s = s.replace(a, '分轮记录见第 306 轮 <a href="' + BASE + 'round-306.md">round-306</a>。')
    b = '得 `git show` 读字。'
    assert s.count(b) == 1
    return s.replace(b, b + LATEST)

fix('map.html', mapf)
fix('now.html', nowf)
fix('index.html', idx)
if dry:
    sys.exit(0)
print('done')
