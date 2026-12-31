import os, subprocess

def rd(p):
    return open(p, 'rb').read().decode('utf-8')

def wr(p, s):
    open(p, 'wb').write(s.encode('utf-8'))

def sub1(s, o, n, t):
    assert s.count(o) == 1, t + ': count=%d' % s.count(o)
    return s.replace(o, n)

def sh(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    assert r.returncode == 0, (a, r.stderr)
    return r.stdout.strip()

def cn5(n):
    d = '零一二三四五六七八九'
    w, q, r = n // 10000, (n // 1000) % 10, n % 1000
    s = d[w] + '万'
    if q:
        s += d[q] + '千'
    h, t, u = r // 100, (r // 10) % 10, r % 10
    if h:
        s += d[h] + '百'
    if t:
        s += ('十' if t == 1 else d[t] + '十')
    if u:
        s += d[u]
    return s

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-295.md"><b>Round 295</b>　索引两页接上第 294 行、份数句到二百五十九份（<code>8eb5520</code>）；十三页的日期行一起收口成 January 2027，换词两页字节不动、三页各长 21（<code>e971383</code>）；map 到 78,992、now 22,010（<code>81c99de</code>）、首页 27,371（<code>7109788</code>）；四份台账收口到 366,307（<code>e742e9d</code> / <code>e182555</code>）；建档 4,630（<code>2afabb9</code>）。</li>'
ROW = '<tr><td>295</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/ci/</code>、<code>docs/rounds/round-295.md</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code>、<code>projects.html</code>、<code>writing.html</code></td><td>索引两页接上第 294 行、主索引份数到二百五十九份，补记页 83,859、主索引 102,863；十三页的日期行一起收口成 <code>Last updated January 2027</code>，换词两页字节不动、换年月句三页各长二十一、八页在页脚前插行，十六页第一次全带日期句、合计 366,307；四份描述型台账分两支收口，Now 四卡换 291–294，核对单补三种日期行写法与零、正、负三种增量；建档 4,630，站点仓 runner 一律改放 <code>.github/workflows/</code></td></tr>'

m = rd('map.html')
L = m.split('\n')
i = [k for k, v in enumerate(L) if v.startswith('<tr><td>294</td>')]
assert len(i) == 1, i
L.insert(i[0] + 1, ROW)
m = '\n'.join(L)
m = sub1(m, '表已排到第 294 行', '表已排到第 295 行', 'p1')
m = sub1(m, '第 294 行是 Round 295 补的，', '第 294 行是 Round 295 补的，第 295 行是 Round 296 补的，', 'p2')
wr('map.html', m)

n = rd('now.html')
n = sub1(n, '现写到 <code>round-294.md</code>（R36 起共二百五十九份），另有一份主索引和一份 153 起的补记（一百四十五行、八万三千八百五十九字节，已排到第 294 行）',
            '现写到 <code>round-295.md</code>（R36 起共二百六十份），另有一份主索引和一份 153 起的补记（一百四十六行、' + cn5(85117) + '字节，已排到第 295 行）', 'ledger')
n = sub1(n, '\n<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-294.md">',
            '\n' + CARD + '\n      <li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-294.md">', 'card-in')
k = n.find('round-291.md"><b>Round 291</b>')
assert k > 0
ls = n.rfind('\n', 0, k)
le = n.find('</a></li>', k) + len('</a></li>')
n = n[:ls] + n[le:]
wr('now.html', n)

x = rd('index.html')
x = sub1(x, '`map.html` 第六节轮次表补第 293 行。\n',
            '`map.html` 第六节轮次表补第 293 行。 R295 站点三笔（`81c99de` / `7109788` / `e971383`）：map 接上第 294 行、到 78,992，now 四卡换 291–294、到 22,010，首页 `Latest` 补 R294 一段、到 27,371；十三页的日期行一起收口成 `Last updated January 2027`，十六页第一次全带日期句、合计 366,307；主页索引两页接上第 294 行、到 83,859 与 102,863（`8eb5520`），四份描述型台账分两支收口（`e742e9d` / `e182555`），建档 4,630（`2afabb9`）；`map.html` 第六节轮次表补第 294 行。\n', 'latest')
x = sub1(x, '分轮记录见第 294 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-294.md">round-294</a>。',
            '分轮记录见第 295 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-295.md">round-295</a>。', 'tail-line')
wr('index.html', x)

assert rd('map.html').count('<tr><td>295</td>') == 1
assert rd('now.html').count('class="round"') == 4
assert rd('now.html').count('round-291.md') == 0
assert rd('index.html').count('round-295</a>') == 1
for p in ('map.html', 'now.html', 'index.html'):
    print(p, os.path.getsize(p))

sh('git', 'add', 'map.html', 'now.html', 'index.html')
sh('git', 'commit', '-q', '-m', 'round-296: map to 295, now cards 292-295, index latest R295')
sh('git', 'push', '-q', 'origin', 'main')
print('pushed', sh('git', 'rev-parse', '--short', 'HEAD'))
