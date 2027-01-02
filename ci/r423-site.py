#!/usr/bin/env python3
# Round 423 site payload: map.html rows 417-418, now.html cards 422-419 and ledger sentence,
# index.html Latest gets rounds 421 and 422.
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve()
for _ in range(5):
    if (ROOT / 'map.html').is_file():
        break
    ROOT = ROOT.parent

MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

MAP417 = ('<tr><td>417</td><td><code>docs/ci/r423-index.py</code>、<code>ci/r423-site.py</code>、<code>docs/rounds/index-tail.md</code>、'
          '<code>docs/rounds/README.md</code>、<code>docs/rounds/round-423.md</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
          '<td>将 R419、R420 两轮欠下的索引与站点两笔补齐：索引两页到 225,382 与 205,093（<code>617ac37</code>）、'
          '站点三页到 181,061 / 21,897 / 84,963（<code>add2df1</code>），<code>map.html</code> 补第 415、416 行、<code>now.html</code> 四卡换 420–417；'
          '十六页合计 523,838 → 525,855；建档 5,824（<code>121e099</code>）</td></tr>')

MAP418 = ('<tr><td>418</td><td><code>docs/ci/r422-ledger-a.py</code>、<code>docs/ci/r422-ledger-b.py</code>、'
          '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
          '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-422.md</code></td>'
          '<td>将五份描述型台账对齐到 R421 截面：核对单到 167,476（新起 <code>### Round 421</code> 章）、短链总账到 87,373、'
          '阅读地图到 129,182、导航审计到 88,443、对账页到 8,351，五份合计 476,724 → 480,825（<code>a075b8b</code>）；'
          '建档 5,725（<code>b5d1c05</code>，sha1 与本机全等）</td></tr>')

CARD422 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-422.md"><b>Round 422</b>　'
           '将五份描述型台账推到 R421 截面：核对单到 167,476（新起 <code>### Round 421</code> 章）、短链总账到 87,373、阅读地图到 129,182、'
           '导航审计到 88,443、对账页到 8,351，五文件一笔落库（<code>a075b8b</code>）；建档 5,725（<code>b5d1c05</code>，sha1 与本机全等）。</a></li>')

CARD421 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-421.md"><b>Round 421</b>　'
           '将 R419、R420 两轮欠下的索引与站点两笔补齐：索引两页到 225,382 与 205,093（<code>617ac37</code>）、'
           '站点三页到 181,061 / 21,897 / 84,963（<code>add2df1</code>），<code>map.html</code> 补第 415、416 行、<code>now.html</code> 四卡换 420–417；'
           '十六页合计 523,838 → 525,855；建档 5,824（<code>121e099</code>）。</a></li>')

NOW_OLD = ('现写到 <code>round-420.md</code>（R36 起共三百八十五份），另有一份主索引和一份 153 起的补记'
           '（二百六十五条、二十二万五千三百八十二字节，已排到第 417 行）')
NOW_NEW = ('现写到 <code>round-422.md</code>（R36 起共三百八十七份），另有一份主索引和一份 153 起的补记'
           '（二百六十七条、二十二万七千零六十一字节，已排到第 419 行）')

SEG421 = (' Round 421 将 R419、R420 两轮欠下的索引与站点两笔补齐：索引两页到 225,382 与 205,093（<code>617ac37</code>）、'
          '站点三页到 181,061 / 21,897 / 84,963（<code>add2df1</code>），<code>map.html</code> 补第 415、416 行、'
          '<code>now.html</code> 四卡换 420–417；十六页合计 523,838 → 525,855；建档 5,824（<code>121e099</code>）。')
SEG422 = (' Round 422 将五份描述型台账推到 R421 截面：核对单到 167,476（新起 <code>### Round 421</code> 章）、短链总账到 87,373、'
          '阅读地图到 129,182、导航审计到 88,443、对账页到 8,351（<code>a075b8b</code>）；建档 5,725（<code>b5d1c05</code>）；'
          '十六页合计仍 525,855。')

EXPECT_MAP = int(os.environ.get('EXPECT_MAP', '182471'))
EXPECT_NOW = int(os.environ.get('EXPECT_NOW', '21772'))
EXPECT_IDX = int(os.environ.get('EXPECT_IDX', '85652'))

m = MAP.read_text(encoding='utf-8').split('\n')
n = NOW.read_text(encoding='utf-8').split('\n')
i = IDX.read_text(encoding='utf-8').split('\n')

assert len(m) == 674, len(m)
assert len(n) == 227, len(n)
assert len(i) == 328, len(i)
assert m[592].startswith('<tr><td>415</td>'), m[592][:30]
assert m[593].startswith('<tr><td>416</td>'), m[593][:30]
assert m[594] == '    </table>', repr(m[594])
assert m[595].count('表已排到第 416 行，') == 1
assert m[595].count('第 416 行是 Round 420 补的，') == 1
assert '表已排到第 418 行' not in m[595]
assert n[95].count(NOW_OLD) == 1
assert n[106].find('round-420.md') > 0 and n[107].find('round-419.md') > 0
assert n[108].find('round-418.md') > 0 and n[109].find('round-417.md') > 0
assert n[110] == '    </ul>', repr(n[110])
assert i[126].endswith('十六页合计仍 523,838。'), i[126][-40:]
assert i[128].count('round-420') == 2, i[128]
assert i[128].count('第 420 轮') == 1, i[128]

B0 = (len('\n'.join(m).encode()), len('\n'.join(n).encode()), len('\n'.join(i).encode()))

m[595] = m[595].replace('表已排到第 416 行，', '表已排到第 418 行，')
m[595] = m[595].replace('第 416 行是 Round 420 补的，',
                        '第 416 行是 Round 420 补的，第 417 行是 Round 421 补的，第 418 行是 Round 422 补的，')
m2 = m[:594] + [MAP417, MAP418] + m[594:]

n[95] = n[95].replace(NOW_OLD, NOW_NEW)
n2 = n[:106] + [CARD422, CARD421] + n[106:108] + n[110:]

i[126] = i[126] + SEG421 + SEG422
i[128] = i[128].replace('round-420', 'round-422').replace('第 420 轮', '第 422 轮')

sm = '\n'.join(m2)
sn = '\n'.join(n2)
si = '\n'.join(i)
bm, bn, bi = len(sm.encode()), len(sn.encode()), len(si.encode())
print('map %d -> %d (%+d) rows %d' % (B0[0], bm, bm - B0[0], len(m2)))
print('now %d -> %d (%+d) rows %d' % (B0[1], bn, bn - B0[1], len(n2)))
print('idx %d -> %d (%+d) rows %d' % (B0[2], bi, bi - B0[2], len(i)))
print('row lengths %d / %d' % (len(MAP417.encode()), len(MAP418.encode())))
print('cards %d / %d' % (len(CARD422.encode()), len(CARD421.encode())))
print('segs %d / %d' % (len(SEG421.encode()), len(SEG422.encode())))

assert sm.count('<tr><td>') == 430, sm.count('<tr><td>')
assert sm.count('    </table>') == 4
assert sm.count('表已排到第 418 行') == 1
assert sm.count('第 418 行是 Round 422 补的') == 1
assert m2[594].startswith('<tr><td>417</td>') and m2[595].startswith('<tr><td>418</td>')
assert m2[596] == '    </table>', repr(m2[596])
assert sn.count('round-422.md') == 2, sn.count('round-422.md')
assert sn.count('round-421.md') == 1, sn.count('round-421.md')
assert n2[106].find('Round 422') > 0 and n2[107].find('Round 421') > 0
assert n2[108].find('Round 420') > 0 and n2[109].find('Round 419') > 0
assert n2[110] == '    </ul>', repr(n2[110])
assert sn.count('<li><a class="round"') == 4
assert si.count('round-422') == 2, si.count('round-422')
assert si.count('第 422 轮') == 1
assert si.count('round-421') == 0

if os.environ.get('DRY'):
    print('derive:', bm, bn, bi)
else:
    assert bm == EXPECT_MAP, (bm, EXPECT_MAP)
    assert bn == EXPECT_NOW, (bn, EXPECT_NOW)
    assert bi == EXPECT_IDX, (bi, EXPECT_IDX)
    MAP.write_text(sm, encoding='utf-8')
    NOW.write_text(sn, encoding='utf-8')
    IDX.write_text(si, encoding='utf-8')
    print('written', bm, bn, bi)
