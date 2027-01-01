import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'
SB = '\u3000'

ROW = '<tr><td>312</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-312.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 311 行、补记页到 106,836、主索引 118,797、份数句到二百七十六份；站点三页一笔到 94,548 / 21,889 / 36,161，Now 四卡换 308–311、台账句到一百六十二条、十万六千八百三十六字节，now 只长了 39 字节；四份描述型台账分两支收口到十六页合计 390,532；建档 2,872；这一轮换了推法：载荷先推、再拉回克隆干跑，长文案只敲一遍，三支回执与本机全等</td></tr>'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-312.md"><b>Round 312</b>' + SB + '索引两页接上第 311 行、份数句到二百七十六份（<code>0ac16f2</code>）；站点三页一笔到 94,548 / 21,889 / 36,161（<code>7368bac</code>）；四份描述型台账分两支收口到 390,532（<code>51d3390</code> / <code>b4686b6</code>）；建档 2,872（<code>a8f2045</code>）；另记一法：载荷先推、再拉回克隆干跑，长文案只敲一遍。</li>'

M = MAP.read_text(encoding='utf-8').split('\n')
hit = [i for i, l in enumerate(M) if l.startswith('<tr><td>311</td>')]
assert len(hit) == 1, len(hit)
i = hit[0]
assert M[i + 1][:13] == '    </table>', repr(M[i + 1])[:30]
M.insert(i + 1, ROW)
j = [i for i, l in enumerate(M) if l.startswith('    <p style="margin-top:14px">表已排到第 311 行')]
assert len(j) == 1, len(j)
k = j[0]
s = M[k]
assert s.count('表已排到第 311 行') == 1
s = s.replace('表已排到第 311 行', '表已排到第 312 行')
old = '，第 311 行是 Round 312 补的，落点'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, '，第 311 行是 Round 312 补的，第 312 行是 Round 313 补的，落点')
M[k] = s
map_new = '\n'.join(M)

W = NOW.read_text(encoding='utf-8').split('\n')
assert W[95].count('<code>round-311.md</code>') == 1
assert W[95].count('二百七十六份') == 1
assert W[95].count('一百六十二条') == 1
assert W[95].count('十万六千八百三十六字节') == 1
assert W[95].count('已排到第 311 行') == 1
l95 = W[95]
l95 = l95.replace('<code>round-311.md</code>', '<code>round-312.md</code>')
l95 = l95.replace('二百七十六份', '二百七十七份')
l95 = l95.replace('一百六十二条', '一百六十三条')
l95 = l95.replace('十万六千八百三十六字节', '十万八千二百一十三字节')
l95 = l95.replace('已排到第 311 行', '已排到第 312 行')
W[95] = l95
assert sum(1 for l in W if l.startswith('<li><a class="round" href=')) == 4
drop = [i for i, l in enumerate(W) if 'docs/rounds/round-308.md"' in l]
assert len(drop) == 1, len(drop)
first = [i for i, l in enumerate(W) if l.startswith('<li><a class="round" href=')][0]
assert 'round-311.md' in W[first]
W[first] = CARD
W[drop[0]] = None
keep = [l for l in W if l is not None]
now_new = '\n'.join(keep)
assert sum(1 for l in keep if l.startswith('<li><a class="round" href=')) == 3
assert len(keep) == len(W) - 1

N = IDX.read_text(encoding='utf-8').split('\n')
assert N[126].count('先 diff 认字才知是写法长短') == 1
ADD = ' 再记 R312：站点三页一笔到 94,548 / 21,889 / 36,161（<code>7368bac</code>），now 只长了 39 字节；四份描述型台账分两支收口到 390,532（<code>51d3390</code> / <code>b4686b6</code>），建档 2,872（<code>a8f2045</code>）；索引两页接上第 311 行、到 106,836 / 118,797（<code>0ac16f2</code>）。'
N[126] = N[126] + ADD
assert N[128].count('round-311') == 2, N[128].count('round-311')
N[128] = '    分轮记录见第 312 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-312.md">round-312</a>。'
idx_new = '\n'.join(N)

if os.environ.get('DRY'):
    print('dry', len(map_new.encode()), len(now_new.encode()), len(idx_new.encode()))
    sys.exit(0)

MAP.write_text(map_new, encoding='utf-8')
NOW.write_text(now_new, encoding='utf-8')
IDX.write_text(idx_new, encoding='utf-8')
print('ok', len(map_new.encode()), len(now_new.encode()), len(idx_new.encode()))
