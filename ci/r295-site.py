import os, pathlib, subprocess

DRY = os.environ.get('DRY') == '1'

def read(p):
    return pathlib.Path(p).read_text(encoding='utf-8')

def write(p, t):
    pathlib.Path(p).write_text(t, encoding='utf-8')

def sz(p):
    return pathlib.Path(p).stat().st_size

def commit(paths, msg):
    subprocess.run(['git', 'config', 'user.name', 'Zile WANG'], check=True)
    subprocess.run(['git', 'config', 'user.email', '629469514@qq.com'], check=True)
    subprocess.run(['git', 'add'] + list(paths), check=True)
    subprocess.run(['git', 'commit', '-m', msg], check=True)
    if DRY:
        print('DRY committed:', msg)
        return
    for _ in range(3):
        if subprocess.run(['git', 'push', 'origin', 'HEAD:main']).returncode == 0:
            return
        subprocess.run(['git', 'pull', '--rebase', '-q', 'origin', 'main'])
    raise SystemExit('push failed: ' + msg)

def check(p, want):
    got = sz(p)
    assert got == want, (p, got, want)
    print('ok', p, got)

ROW294 = ('<tr><td>294</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
 '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
 '<code>docs/site-nav-audit.md</code>、<code>docs/ci/</code>、<code>docs/rounds/round-294.md</code>、'
 '<code>map.html</code>、<code>now.html</code>、<code>index.html</code>、<code>projects.html</code>、'
 '<code>writing.html</code>、<code>ci/README.md</code></td>'
 '<td>索引两页接上第 293 行、主索引份数到二百五十八份，补记页 82,707、主索引 102,298；'
 '站点三页页脚月份从 <code>December 2026</code> 换成 <code>January 2027</code>，另十三页本来没有这一行，换词按正文记账、各短一字节；'
 '四份描述型台账分两支收口到 364,471，Now 四卡换 290–293，核对单补页脚换词与负增量记账两处；'
 '站点仓 <code>ci/README.md</code> 新建 2,869，将两层分工与三段结构写清；建档 4,663，六节记到「图」一节</td></tr>')

CARD294 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-294.md">'
 '<b>Round 294</b>　索引两页接上第 293 行、份数句到二百五十八份（<code>0b05b5f</code>）；'
 '三页页脚月份换成 January 2027，换词按正文记账、各短一字节（<code>7697eb5</code>）；'
 '四份台账收口到 364,471（<code>7923f5b</code> / <code>f109aa3</code>）；'
 '站点仓 ci/README.md 新建 2,869（<code>d4553d9</code>）；建档 4,663（<code>b33850b</code>）。</li>')

check('map.html', 77908)
check('now.html', 21934)

t = read('map.html')
lines = t.split('\n')
idx = [i for i, l in enumerate(lines) if l.startswith('<tr><td>293</td>')]
assert len(idx) == 1, idx
lines.insert(idx[0] + 1, ROW294)
t = '\n'.join(lines)
old = '表已排到第 293 行，从 01 到现在一条不欠；'
assert t.count(old) == 1
t = t.replace(old, '表已排到第 294 行，从 01 到现在一条不欠；')
old2 = '，第 293 行是 Round 294 补的，落点与一句话都取自各轮自己的档案'
assert t.count(old2) == 1
t = t.replace(old2, '，第 293 行是 Round 294 补的，第 294 行是 Round 295 补的，落点与一句话都取自各轮自己的档案')
write('map.html', t)

t = read('now.html')
for o, n in [('现写到 <code>round-293.md</code>（R36 起共二百五十八份）',
              '现写到 <code>round-294.md</code>（R36 起共二百五十九份）'),
             ('（一百四十四行、八万二千七百零七字节，已排到第 293 行）',
              '（一百四十五行、八万三千八百五十九字节，已排到第 294 行）')]:
    assert t.count(o) == 1, o
    t = t.replace(o, n)
lines = t.split('\n')
idx = [i for i, l in enumerate(lines) if 'class="round" href=' in l]
assert idx == [106, 107, 108, 109], idx
new_block = ['      ' + l.lstrip() for l in lines[106:109]]
lines[106:110] = [CARD294] + new_block
write('now.html', '\n'.join(lines))

check('map.html', 78971)
check('now.html', 22010)
commit(['map.html', 'now.html'], 'site: map round table to row 294, now cards 291-294')

check('index.html', 26973)
t = read('index.html')
old = '；`map.html` 第六节轮次表补第 292 行。'
assert t.count(old) == 1
seg = ('；`map.html` 第六节轮次表补第 292 行。 R294 索引两页接上第 293 行、到 82,707 与 102,298（`0b05b5f`），'
 '三页页脚月份换成 January 2027、换词按正文记账，projects 与 writing 各短一字节（`7697eb5`），'
 '四份描述型台账分两支收口到 364,471（`7923f5b` / `f109aa3`），站点仓 `ci/README.md` 新建（`d4553d9`），'
 '建档 4,663（`b33850b`）；`map.html` 第六节轮次表补第 293 行。')
t = t.replace(old, seg)
o2 = '分轮记录见第 293 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-293.md">round-293</a>。'
assert t.count(o2) == 1
t = t.replace(o2, '分轮记录见第 294 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-294.md">round-294</a>。')
write('index.html', t)
check('index.html', 27371)
commit(['index.html'], 'site: index latest R294 segment, round link to 294')

for p in ('now.html', 'onemore.html'):
    t = read(p)
    o = '最后更新：2026-12-31 · '
    assert t.count(o) == 1, p
    write(p, t.replace(o, 'Last updated January 2027 · '))

for p, want_in, want_out in [('map.html', 78971, 78992), ('repos.html', 18351, 18372), ('stack.html', 17733, 17754)]:
    check(p, want_in)
    t = read(p)
    o = '    2026 · <a href='
    assert t.count(o) == 1, p
    write(p, t.replace(o, '    Last updated January 2027 · <a href='))
    check(p, want_out)

for p, want_in, want_out in [('404.html', 11398, 11429), ('colophon.html', 16430, 16459),
                             ('gallery.html', 35409, 35440), ('essays.html', 15843, 15872),
                             ('essay-harness.html', 16238, 16267), ('essay-harness-cost.html', 13857, 13886),
                             ('essay-gates.html', 13949, 13978), ('essay-payoff.html', 14907, 14936)]:
    check(p, want_in)
    t = read(p)
    assert t.count('</footer>') == 1, p
    lines = t.split('\n')
    idx = [i for i, l in enumerate(lines) if l.strip() == '</footer>']
    assert len(idx) == 1, p
    i = idx[0]
    ind = ' ' * (len(lines[i]) - len(lines[i].lstrip()) + 2)
    lines.insert(i, ind + 'Last updated January 2027.')
    write(p, '\n'.join(lines))
    check(p, want_out)

check('now.html', 22010)
check('onemore.html', 13616)
commit(['map.html', 'repos.html', 'stack.html', 'now.html', 'onemore.html', '404.html', 'colophon.html',
        'gallery.html', 'essays.html', 'essay-harness.html', 'essay-harness-cost.html',
        'essay-gates.html', 'essay-payoff.html'], 'site: footer date line on thirteen pages')

total = sum(pathlib.Path(f).stat().st_size for f in pathlib.Path('.').glob('*.html'))
print('SUM', total)
assert total == 366307, total
print('done')
