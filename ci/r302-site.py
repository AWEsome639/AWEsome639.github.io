import os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


def rd(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


def one(lines, pred, what):
    hits = [i for i, l in enumerate(lines) if pred(l)]
    assert len(hits) == 1, '%s: %d hits' % (what, len(hits))
    return hits[0]


# ---------- map.html ----------
p = 'map.html'
s = rd(p)
lines = s.split('\n')
i = one(lines, lambda l: l.startswith('<tr><td>300</td>'), 'map row 300')
assert lines[i + 1] == '    </table>', repr(lines[i + 1])
row = (
    '<tr><td>301</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
    '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-301.md</code>、<code>docs/ci/</code>、'
    '<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
    '<td>索引两页接上第 300 行、补记页到 91,795、主索引 106,790、份数句到二百六十五份；'
    '站点三页一笔到 84,356 / 21,740 / 30,132，Now 四卡换 297–300、台账句到一百五十一条、九万一千七百九十五字节，'
    'now 只长 7 字节，是连续三轮变短之后头一次回长；四份描述型台账分两支收口到十六页合计 374,162；'
    '建档 3,285；另有两笔 runner 修正，单行 <code>run</code> 段被 YAML 断在冒号加空格上</td></tr>'
)
lines.insert(i + 1, row)
s2 = '\n'.join(lines)
assert s2.count('<tr><td>301</td>') == 1
assert s2.count('表已排到第 300 行') == 1
s2 = s2.replace('表已排到第 300 行', '表已排到第 301 行')
assert s2.count('，落点与一句话都取自各轮自己的档案') == 1
s2 = s2.replace('，落点与一句话都取自各轮自己的档案', '，第 301 行是 Round 302 补的，落点与一句话都取自各轮自己的档案')
wr(p, s2)
print('map', len(s.encode()), '->', len(s2.encode()))

# ---------- now.html ----------
p = 'now.html'
s = rd(p)
old = ('现写到 <code>round-300.md</code>（R36 起共二百六十五份），另有一份主索引和一份 153 起的补记'
       '（一百五十一条、九万一千七百九十五字节，已排到第 300 行）')
new = ('现写到 <code>round-301.md</code>（R36 起共二百六十六份），另有一份主索引和一份 153 起的补记'
       '（一百五十二条、九万三千二百四十字节，已排到第 301 行）')
assert s.count(old) == 1
s = s.replace(old, new)

lines = s.split('\n')
hits = [n for n, l in enumerate(lines) if l.strip() == '<ul class="now">' and 'class="round" href' in lines[n + 1]]
assert len(hits) == 1, 'now card ul: %d hits' % len(hits)
i = hits[0]
card = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-301.md">'
    '<b>Round 301</b>　索引两页接上第 300 行、份数句到二百六十五份（<code>efeebb6</code>）；'
    '站点三页一笔到 84,356 / 21,740 / 30,132（<code>da4f5be</code>）；'
    '四份描述型台账分两支收口到 374,162（<code>dcdfa56</code> / <code>9a2edae</code>）；'
    '建档 3,285（<code>9b97aa6</code>）；另有两笔 runner 修正，单行 <code>run</code> 段被 YAML 断在冒号加空格上。</li>'
)
lines.insert(i + 1, card)
j = one(lines, lambda l: 'round-297.md' in l and '<b>Round 297</b>' in l, 'now card 297')
del lines[j]
s2 = '\n'.join(lines)
assert s2.count('round-301.md') == 2, s2.count('round-301.md')
assert s2.count('round-297.md') == 0, s2.count('round-297.md')
wr(p, s2)
print('now', len(s.encode()), '->', len(s2.encode()))

# ---------- index.html ----------
p = 'index.html'
s = rd(p)
lines = s.split('\n')
k = one(lines, lambda l: l.startswith('    <b>Latest:</b>'), 'latest line')
assert lines[k].rstrip('\n').endswith('第六节轮次表补第 299 行。'), repr(lines[k][-40:])
lines[k] = lines[k].rstrip('\n') + (
    'R301 站点一笔（`da4f5be`）：map 接上第 300 行、到 84,356，now 四卡换 297–300、到 21,740，'
    '首页 `Latest` 补 R300 一段、到 30,132，十六页合计 374,162；主页索引两页接上第 299 行、到 91,795 与 106,790'
    '（`efeebb6`），四份描述型台账分两支收口（`dcdfa56` / `9a2edae`），建档 3,285（`9b97aa6`）；'
    '第六节轮次表补第 300 行。另有两笔 runner 修正（`0e609ec` / `4eeb538`）：单行 `run` 段被 YAML 断在冒号加空格上。'
)
s2 = '\n'.join(lines)
old = '分轮记录见第 300 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-300.md">round-300</a>。'
new = '分轮记录见第 301 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-301.md">round-301</a>。'
assert s2.count(old) == 1
s2 = s2.replace(old, new)
wr(p, s2)
print('index', len(s.encode()), '->', len(s2.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
