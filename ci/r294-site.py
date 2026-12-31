import hashlib, pathlib

def sz(p): return len(pathlib.Path(p).read_bytes())
def s1(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()

EXPECT = {
    'map.html': (77217, 'a1df7b34cc24ea8ef79e9ba5083cf94bf569a266'),
    'now.html': (21799, '8cdfedf611edc7f0b8304552e1f21baea051d9cd'),
}

ROW = '<tr><td>293</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/ci/</code>、<code>docs/rounds/round-293.md</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 292 行、主索引份数到二百五十七份，补记页 81,585、主索引 101,670；载荷改纯 <code>.py</code>、runner 只留取文件与 <code>exec</code> 两行，分层写进 <code>docs/ci/README.md</code>；四份描述型台账分两支收口到 363,130，Now 四卡换 289–292，核对单补两仓路径之别；建档 4,575，另以等宽替换将自述字节写准</td></tr>'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-293.md"><b>Round 293</b>\u3000索引两页接上第 292 行：补记页 81,585、主索引 101,670、份数句到二百五十七份（<code>9670a21</code>）；载荷改纯 .py、runner 只留取文件与 exec（<code>c49b57b</code>）；站点三页到 77,217 / 21,799 / 26,456（<code>65d81b5</code> / <code>a314f29</code>）；四份台账到 363,130（<code>5c4db19</code> / <code>1d2f485</code>）；建档 4,575（<code>99d4f242</code>）、等宽替换订正（<code>6221d09</code>）</a></li>'

for p, (n, h) in EXPECT.items():
    assert sz(p) == n, (p, 'size', sz(p))
    assert s1(p) == h, (p, 'sha1', s1(p))

m = pathlib.Path('map.html').read_text(encoding='utf-8')
lines = m.split('\n')
hit = [i for i, l in enumerate(lines) if l.startswith('<tr><td>292</td>')]
assert len(hit) == 1, ('map row292', hit)
lines.insert(hit[0] + 1, ROW)
m = '\n'.join(lines)
for old, new in [
    ('表已排到第 292 行', '表已排到第 293 行'),
    ('第 292 行是 Round 293 补的，落点与一句话', '第 292 行是 Round 293 补的，第 293 行是 Round 294 补的，落点与一句话'),
]:
    assert m.count(old) == 1, ('map op', old[:30], m.count(old))
    m = m.replace(old, new)
pathlib.Path('map.html').write_text(m, encoding='utf-8')
print('map', EXPECT['map.html'][0], '->', len(m.encode()))

n = pathlib.Path('now.html').read_text(encoding='utf-8')
for old, new in [
    ('<code>round-292.md</code>（R36 起共二百五十七份）', '<code>round-293.md</code>（R36 起共二百五十八份）'),
    ('一百四十三行、八万一千五百八十五字节，已排到第 292 行', '一百四十四行、八万二千七百零七字节，已排到第 293 行'),
]:
    assert n.count(old) == 1, ('now op', old[:30], n.count(old))
    n = n.replace(old, new)
lines = n.split('\n')
hit = [i for i, l in enumerate(lines) if 'class="round" href=' in l]
assert len(hit) == 4 and hit == list(range(hit[0], hit[0] + 4)), hit
lines[hit[0]:hit[3] + 1] = [CARD] + ['      ' + lines[j].lstrip() for j in hit[:3]]
n = '\n'.join(lines)
pathlib.Path('now.html').write_text(n, encoding='utf-8')
print('now', EXPECT['now.html'][0], '->', len(n.encode()))
