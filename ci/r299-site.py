import io, subprocess

MAP = 'map.html'
NOW = 'now.html'
IDX = 'index.html'

ROW298 = '<tr><td>298</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-298.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 297 行、补记页到 87,839、主索引 104,658、份数句到二百六十二份；站点三页一笔到 81,837 / 21,952 / 28,780，Now 四卡换 294–297、台账句到一百四十八行、八万七千八百三十九字节，其中 now 换四张卡反而短了 115 字节；四份描述型台账分两支收口到十六页合计 370,503；建档 3,719</td></tr>'

CARD298 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-298.md"><b>Round 298</b>　索引两页接上第 297 行、份数句到二百六十二份（<code>a101978</code>）；站点三页一笔到 81,837 / 21,952 / 28,780（<code>d0f200b</code>）；四份描述型台账分两支收口到 370,503（<code>9e21c99</code> / <code>b93fe3f</code>）；建档 3,719（<code>73e60eb</code>）。</li>'

LATEST298 = ' R298 站点一笔（`d0f200b`）：map 接上第 297 行、到 81,837，now 四卡换 294–297、到 21,952，首页 `Latest` 补 R297 一段、到 28,780，十六页合计 370,503；主页索引两页接上第 297 行、到 87,839 与 104,658（`a101978`），四份描述型台账分两支收口（`9e21c99` / `b93fe3f`），建档 3,719（`73e60eb`）；第六节轮次表补第 297 行。'


def rd(p):
    return io.open(p, encoding='utf-8').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


s = rd(MAP)
lines = s.split('\n')
hits = [i for i, l in enumerate(lines) if l.startswith('<tr><td>297</td>')]
assert len(hits) == 1, hits
lines.insert(hits[0] + 1, ROW298)
s = '\n'.join(lines)
assert s.count(ROW298) == 1
old = '表已排到第 297 行，'
assert s.count(old) == 1
s = s.replace(old, '表已排到第 298 行，')
old2 = '第 297 行是 Round 298 补的，'
assert s.count(old2) == 1
s = s.replace(old2, '第 297 行是 Round 298 补的，第 298 行是 Round 299 补的，')
wr(MAP, s)
print('map', len(s.encode('utf-8')))

s = rd(NOW)
lines = s.split('\n')
c297 = [i for i, l in enumerate(lines) if l.startswith('<li><a class="round"') and 'round-297.md' in l]
assert len(c297) == 1, c297
lines.insert(c297[0], CARD298)
c294 = [i for i, l in enumerate(lines) if 'round-294.md' in l and 'class="round"' in l]
assert len(c294) == 1, c294
del lines[c294[0]]
s = '\n'.join(lines)
assert s.count('round-298.md') == 1 and s.count('round-294.md') == 0
assert s.count(CARD298) == 1
old = '<code>round-297.md</code>（R36 起共二百六十二份），另有一份主索引和一份 153 起的补记（一百四十八行、八万七千八百三十九字节，已排到第 297 行）'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, '<code>round-298.md</code>（R36 起共二百六十三份），另有一份主索引和一份 153 起的补记（一百四十九行、八万九千零三十一字节，已排到第 298 行）')
wr(NOW, s)
print('now', len(s.encode('utf-8')))

s = rd(IDX)
lines = s.split('\n')
hits = [i for i, l in enumerate(lines) if l.startswith('    <b>Latest:</b>')]
assert len(hits) == 1, hits
i = hits[0]
tail = '第六节轮次表补第 296 行。'
assert lines[i].rstrip().endswith(tail), lines[i][-40:]
lines[i] = lines[i].rstrip() + LATEST298
j = [k for k, l in enumerate(lines) if l.startswith('    分轮记录见第 297 轮 ')]
assert len(j) == 1, j
lines[j[0]] = lines[j[0]].replace('第 297 轮 ', '第 298 轮 ').replace('round-297', 'round-298')
s = '\n'.join(lines)
assert s.count(LATEST298) == 1
assert '分轮记录见第 298 轮 ' in s and 'round-298</a>' in s
wr(IDX, s)
print('index', len(s.encode('utf-8')))

subprocess.check_call(['git', 'add', MAP, NOW, IDX])
subprocess.check_call(['git', 'commit', '-q', '-m', 'docs: site three pages to round 298'])
subprocess.check_call(['git', 'push', '-q', 'origin', 'HEAD:main'])
print('pushed')
