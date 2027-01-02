import hashlib, os, sys

MAP = 'map.html'
NOW = 'now.html'
IDX = 'index.html'
DRY = os.environ.get('DRY') == '1'

ROW413 = ('<tr><td>413</td><td><code>docs/ci/r417-index.py</code>、<code>ci/r417-site.py</code>、'
          '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/rounds/round-417.md</code>、'
          '<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
          '<td>将 R415、R416 两轮欠下的索引与站点两笔补齐：索引两页到 221,873 与 202,866（<code>e5c0956</code>）、'
          '站点三页到 178,090 / 21,936 / 83,455（<code>01cf1ca</code>），<code>map.html</code> 补第 411、412 行、'
          '<code>now.html</code> 四卡换 416–413；十六页合计 518,982 → 521,415；建档 4,540（<code>eeb2c20</code>）</td></tr>')

ROW414 = ('<tr><td>414</td><td><code>docs/ci/r418-ledger-a.py</code>、<code>docs/ci/r418-ledger-b.py</code>、'
          '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
          '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/r418-fix.py</code>、'
          '<code>docs/rounds/round-418.md</code></td>'
          '<td>将五份描述型台账推到 R417 截面：核对单到 163,053（新起 <code>### Round 417</code> 章）、短链总账到 86,152、'
          '阅读地图到 128,038、导航审计到 86,710、对账页到 8,205（<code>ca2ecd9</code>）；另补一支订正，将 '
          '<code>site-nav-audit.md</code> 里反插的 R417 段换到 R415 之后并归一空行（<code>b0a7a63</code>，86,709）；'
          '建档 4,943（<code>3c2d647</code>）；十六页合计仍 521,415</td></tr>')

CARD418 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-418.md">'
           '<b>Round 418</b>\u3000将五份描述型台账推到 R417 截面：核对单到 163,053（新起 <code>### Round 417</code> 章）、'
           '短链总账到 86,152、阅读地图到 128,038、导航审计到 86,710、对账页到 8,205，五文件一笔落库（<code>ca2ecd9</code>）；'
           '另补一支订正将 <code>site-nav-audit.md</code> 里反插的 R417 段换到 R415 之后并归一空行（<code>b0a7a63</code>，86,709）；'
           '建档 4,943（<code>3c2d647</code>）。</a></li>')

CARD417 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-417.md">'
           '<b>Round 417</b>\u3000将 R415、R416 两轮欠下的索引与站点两笔补齐：索引两页到 221,873 与 202,866（<code>e5c0956</code>）、'
           '站点三页到 178,090 / 21,936 / 83,455（<code>01cf1ca</code>），<code>map.html</code> 补第 411、412 行、'
           '<code>now.html</code> 四卡换 416–413；十六页合计 518,982 → 521,415；建档 4,540（<code>eeb2c20</code>）。</a></li>')

SEG417 = (' Round 417 将 R415、R416 两轮欠下的索引与站点两笔补齐：索引两页到 221,873 与 202,866（<code>e5c0956</code>）、'
          '站点三页到 178,090 / 21,936 / 83,455（<code>01cf1ca</code>），<code>map.html</code> 补第 411、412 行、'
          '<code>now.html</code> 四卡换 416–413；十六页合计 518,982 → 521,415；建档 4,540（<code>eeb2c20</code>）。')

SEG418 = (' Round 418 将五份描述型台账推到 R417 截面：核对单到 163,053（新起 <code>### Round 417</code> 章）、'
          '短链总账到 86,152、阅读地图到 128,038、导航审计到 86,710、对账页到 8,205（<code>ca2ecd9</code>），'
          '另补一支订正将 <code>site-nav-audit.md</code> 里反插的 R417 段换到 R415 之后（<code>b0a7a63</code>，86,709）；'
          '建档 4,943（<code>3c2d647</code>）；十六页合计仍 521,415。')

def rd(p):
    with open(p, encoding='utf-8') as f:
        return f.read()

def wr(p, s):
    with open(p, 'w', encoding='utf-8') as f:
        f.write(s)

M = rd(MAP).split('\n')
N = rd(NOW).split('\n')
I = rd(IDX).split('\n')

assert len(M) == 670, len(M)
assert len(N) == 227, len(N)
assert len(I) == 328, len(I)

# map: 先改表后句，再插行（不拿插入前的行号）
si = [k for k, l in enumerate(M) if '表已排到第 412 行' in l]
assert len(si) == 1, si
k = si[0]
M[k] = M[k].replace('表已排到第 412 行', '表已排到第 414 行', 1)
anchor = '落点与一句话都取自各轮自己的档案'
assert M[k].count(anchor) == 1
M[k] = M[k].replace(anchor, '第 413 行是 Round 417 补的，第 414 行是 Round 418 补的，' + anchor, 1)

ri = [j for j, l in enumerate(M) if l.startswith('<tr><td>412</td>')]
assert len(ri) == 1, ri
M = M[:ri[0] + 1] + [ROW413, ROW414] + M[ri[0] + 1:]
M2 = '\n'.join(M)
assert M2.count('<tr><td>') == 426, M2.count('<tr><td>')
assert sum(1 for l in M if l.startswith('<tr><td>')) == 302
assert M2.count('<table') == 4 and M2.count('</table>') == 4

# now: 台账句 + 四卡
assert N[95].count('round-416.md') == 1, N[95][:60]
assert N[95].count('共三百八十一份') == 1
assert N[95].count('二百六十一条') == 1
assert N[95].count('二十二万一千八百七十三字节') == 1
assert N[95].count('已排到第 413 行') == 1
N[95] = (N[95].replace('round-416.md', 'round-418.md', 1)
             .replace('共三百八十一份', '共三百八十三份', 1)
             .replace('二百六十一条', '二百六十三条', 1)
             .replace('二十二万一千八百七十三字节', '二十二万三千七百零三字节', 1)
             .replace('已排到第 413 行', '已排到第 415 行', 1))
assert N[106].count('round-416.md') == 1 and N[107].count('round-415.md') == 1
assert N[110] == '    </ul>', repr(N[110])
N = N[:106] + [CARD418, CARD417, N[106], N[107]] + N[110:]

# index: Latest 续两段，尾指到 round-418
assert I[126].rstrip().endswith('十六页合计仍 518,982。'), I[126][-40:]
assert I[128].count('round-416') == 2, I[128]
I[126] = I[126] + SEG417 + SEG418
I[128] = I[128].replace('第 416 轮', '第 418 轮', 1).replace('round-416.md', 'round-418.md', 1).replace('round-416</a>', 'round-418</a>', 1)
assert 'round-418.md' in I[128] and 'round-418</a>' in I[128], I[128]

M2 = '\n'.join(M)
N2 = '\n'.join(N)
I2 = '\n'.join(I)
for name, s in (('map', M2), ('now', N2), ('index', I2)):
    b = s.encode()
    print(name, len(b), 'lines', s.count('\n') + 1, hashlib.sha1(b).hexdigest()[:10])

EXPECT_MAP = 179651
EXPECT_NOW = 21979
EXPECT_IDX = 84274
if DRY:
    sys.exit(0)
assert len(M2.encode()) == EXPECT_MAP, (len(M2.encode()), EXPECT_MAP)
assert len(N2.encode()) == EXPECT_NOW, (len(N2.encode()), EXPECT_NOW)
assert len(I2.encode()) == EXPECT_IDX, (len(I2.encode()), EXPECT_IDX)
wr(MAP, M2)
wr(NOW, N2)
wr(IDX, I2)
print('WROTE')
