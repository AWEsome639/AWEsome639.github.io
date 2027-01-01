import os, sys, pathlib, subprocess

def die(m):
    print('FAIL ' + m)
    sys.exit(1)

def one(s, old, new, tag):
    n = s.count(old)
    if n != 1:
        die('%s count=%d' % (tag, n))
    return s.replace(old, new)

# ---------- map.html ----------
p = pathlib.Path('map.html')
s = p.read_text(encoding='utf-8')

ROW = ('<tr><td>299</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
       '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
       '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
       '<code>docs/rounds/round-299.md</code>、<code>docs/ci/</code>、<code>map.html</code>、'
       '<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 298 行、补记页到 90,316、'
       '主索引 106,118、份数句到二百六十四份；站点三页一笔到 82,655 / 21,864 / 29,174，'
       'Now 四卡换 295–298、台账句到一百四十九行、八万九千零三十一字节，now 又短 88 字节；'
       '四份描述型台账分两支收口到十六页合计 371,627；建档 3,303</td></tr>')

if '<tr><td>299</td>' in s:
    die('map already has row 299')
L = s.split('\n')
hit = [i for i, l in enumerate(L) if l.startswith('<tr><td>298</td>')]
if len(hit) != 1:
    die('map anchor 298 hit=%r' % hit)
L.insert(hit[0] + 1, ROW)
s = '\n'.join(L)

s = one(s, '表已排到第 298 行，从 01 到现在', '表已排到第 299 行，从 01 到现在', 'map head sentence')
s = one(s, '第 297 行是 Round 298 补的，第 298 行是 Round 299 补的，落点与一句话',
        '第 298 行是 Round 299 补的，第 299 行是 Round 300 补的，落点与一句话', 'map tail sentence')
p.write_text(s, encoding='utf-8')
print('map.html %d' % len(s.encode('utf-8')))

# ---------- now.html ----------
q = pathlib.Path('now.html')
t = q.read_text(encoding='utf-8')

t = one(t, '现写到 <code>round-298.md</code>（R36 起共二百六十三份）',
        '现写到 <code>round-299.md</code>（R36 起共二百六十四份）', 'now ledger file')
t = one(t, '（一百四十九行、八万九千零三十一字节，已排到第 298 行）',
        '（一百五十行、九万零三百一十六字节，已排到第 299 行）', 'now ledger numbers')

CARD = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-299.md">'
        '<b>Round 299</b>　索引两页接上第 298 行、份数句到二百六十三份（<code>580e3f4</code>）；'
        '站点三页一笔到 82,655 / 21,864 / 29,174（<code>ec1c4ee</code>）；'
        '四份描述型台账分两支收口到 371,627（<code>3aa2112</code> / <code>6fd1634</code>）；'
        '建档 3,303（<code>8d73685</code>）。</li>')

lines = t.split('\n')
hit = [i for i, l in enumerate(lines) if l.startswith(
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-298.md"')]
if len(hit) != 1:
    die('now card 298 hit=%r' % hit)
lines.insert(hit[0], CARD)
drop = [i for i, l in enumerate(lines) if 'round-295.md' in l and '<b>Round 295</b>' in l]
if len(drop) != 1:
    die('now card 295 hit=%r' % drop)
del lines[drop[0]]
t = '\n'.join(lines)
q.write_text(t, encoding='utf-8')
print('now.html %d' % len(t.encode('utf-8')))

# ---------- index.html ----------
r = pathlib.Path('index.html').read_text(encoding='utf-8')
SEG = (' R299 站点一笔（`ec1c4ee`）：map 接上第 298 行、到 82,655，now 四卡换 295–298、到 21,864，'
       '首页 `Latest` 补 R298 一段、到 29,174，十六页合计 371,627；主页索引两页接上第 298 行、'
       '到 89,031 与 105,421（`580e3f4`），四份描述型台账分两支收口（`3aa2112` / `6fd1634`），'
       '建档 3,303（`8d73685`）；第六节轮次表补第 298 行。'
       'R300 将三百轮的截面收进一页'
       ' <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/three-hundred.md">three-hundred</a>'
       '（`458aa91`），主索引份数句到二百六十四份、补记页到 90,316（`0364760`）。')
r = one(r, '第六节轮次表补第 297 行。', '第六节轮次表补第 297 行。' + SEG, 'index latest tail')
r = one(r, '分轮记录见第 298 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-298.md">round-298</a>。',
        '分轮记录见第 299 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-299.md">round-299</a>。',
        'index round link')
pathlib.Path('index.html').write_text(r, encoding='utf-8')
print('index.html %d' % len(r.encode('utf-8')))

if os.environ.get('DRY'):
    sys.exit(0)

subprocess.check_call(['git', 'add', 'map.html', 'now.html', 'index.html'])
subprocess.check_call(['git', 'commit', '-q', '-m', 'site: three pages to round 299'])
subprocess.check_call(['git', 'push', '-q', 'origin', 'main'])
print('pushed')
