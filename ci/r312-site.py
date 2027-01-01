import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MP = ROOT / 'map.html'
NP = ROOT / 'now.html'
IP = ROOT / 'index.html'
SB = '\u3000'

s = MP.read_text(encoding='utf-8')
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('<tr><td>310</td>')]
assert len(i) == 1, i
i = i[0]
assert L[i + 1].strip() == '</table>', repr(L[i + 1][:16])
ROW = '<tr><td>311</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-311.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 310 行、补记页到 105,395、主索引 117,816、份数句到二百七十五份；站点三页一笔到 93,653 / 21,850 / 35,652，Now 四卡换 307–310、台账句到一百六十一条、十万五千三百九十五字节，now 长了 18 字节；四份描述型台账分两支收口到十六页合计 389,089；建档 3,211；这一轮逮住一处回执坑：回执比本机少五字节，先 diff 认字才知是写法长短</td></tr>'
L.insert(i + 1, ROW)
assert L[i + 2].strip() == '</table>'
s = '\n'.join(L)
assert s.count('<tr><td>311</td>') == 1
old = '表已排到第 310 行'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, '表已排到第 311 行')
old2 = '第 310 行是 Round 311 补的，'
assert s.count(old2) == 1, s.count(old2)
s = s.replace(old2, old2 + '第 311 行是 Round 312 补的，')

n = NP.read_text(encoding='utf-8')
L3 = n.split('\n')
t = [k for k, l in enumerate(L3) if '另有一份主索引和一份 153 起的补记' in l]
assert len(t) == 1, t
t = t[0]
line = L3[t]
line = line.replace('round-310.md', 'round-311.md')
assert line.count('round-311.md') == 1
line = line.replace('共二百七十五份', '共二百七十六份')
line = line.replace('一百六十一条、十万五千三百九十五字节，已排到第 310 行', '一百六十二条、十万六千八百三十六字节，已排到第 311 行')
assert '十万六千八百三十六字节' in line and '第 311 行' in line
L3[t] = line
c = [k for k, l in enumerate(L3) if 'class="round" href' in l]
assert len(c) == 4 and c == list(range(c[0], c[0] + 4)), c
CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-311.md"><b>Round 311</b>' + SB + '索引两页接上第 310 行、份数句到二百七十五份（<code>5aaafae</code>）；站点三页一笔到 93,653 / 21,850 / 35,652（<code>b3d89c8</code>）；四份描述型台账分两支收口到 389,089（<code>2b8c890</code> / <code>00138aa</code>）；建档 3,211（<code>601b6ae</code>）；另记一法：回执与本地不相等时先 diff 认字，别急着判成编码事故。</li>'
L3.insert(c[0], CARD)
L3 = [l for l in L3 if 'round-307.md' not in l]
assert sum(1 for l in L3 if 'class="round" href' in l) == 4
n = '\n'.join(L3)

x = IP.read_text(encoding='utf-8')
L4 = x.split('\n')
q = [k for k, l in enumerate(L4) if '<b>Latest:</b>' in l]
assert len(q) == 1, q
q = q[0]
TAILQ = '另记：干跑的出口要写在写盘之前——写在后面，干跑自己就把文件改了。'
assert L4[q].count(TAILQ) == 1, L4[q].count(TAILQ)
NEW = '这一轮五笔：索引两页接上第 310 行、到 105,395 与 117,816（<code>5aaafae</code>）；站点三页一笔，map 补第 310 行、到 93,653，now 四卡换 307–310、到 21,850，首页到 35,652（<code>b3d89c8</code>），十六页合计 389,089；四份描述型台账分两支收口（<code>2b8c890</code> / <code>00138aa</code>），建档 3,211（<code>601b6ae</code>）；第六节轮次表补第 310 行。另记：回执比本机少五字节，先 diff 认字才知是写法长短。'
L4[q] = L4[q].replace(TAILQ, TAILQ + NEW)
r = [k for k, l in enumerate(L4) if l.startswith('    分轮记录见第 310 轮')]
assert len(r) == 1, r
L4[r[0]] = '    分轮记录见第 311 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-311.md">round-311</a>。'
assert L4[r[0]].count('round-311') == 2
x = '\n'.join(L4)

if os.environ.get('DRY'):
    print('dry', len(s.encode()), len(n.encode()), len(x.encode()))
    sys.exit(0)

MP.write_text(s, encoding='utf-8')
NP.write_text(n, encoding='utf-8')
IP.write_text(x, encoding='utf-8')
print('ok', len(s.encode()), len(n.encode()), len(x.encode()))
