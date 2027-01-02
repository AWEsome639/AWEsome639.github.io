#!/usr/bin/env python3
# Round 421 site payload: map rows 415-416, now cards 420-417, index Latest R419/R420.
import os
from pathlib import Path

ROOT = Path(__file__).resolve()
for _ in range(6):
    if (ROOT / 'map.html').is_file():
        break
    ROOT = ROOT.parent

MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

MAP415 = ('<tr><td>415</td><td><code>docs/ci/r419-index.py</code>、<code>ci/r419-site.py</code>、<code>docs/rounds/index-tail.md</code>、'
          '<code>docs/rounds/README.md</code>、<code>docs/rounds/round-419.md</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code>'
          '</td><td>将 R417、R418 两轮欠下的索引与站点两笔补齐：索引两页到 223,703 与 203,968（<code>effabba</code>）、'
          '站点三页到 179,651 / 21,979 / 84,274（<code>f511aec</code>），<code>map.html</code> 补第 413、414 行、<code>now.html</code> 四卡换 418–415；'
          '十六页合计 521,415 → 523,838；建档 4,787（<code>b04a0b7</code>）</td></tr>')

MAP416 = ('<tr><td>416</td><td><code>docs/ci/r420-ledger-a.py</code>、<code>docs/ci/r420-ledger-b.py</code>、<code>docs/publish-checks.md</code>、'
          '<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、'
          '<code>docs/rounds/round-420.md</code></td><td>将五份描述型台账对齐到 R419 截面：核对单到 165,464（新起 <code>### Round 419</code> 章）、'
          '短链总账到 86,759、阅读地图到 128,620、导航审计到 87,603、对账页到 8,278，五份合计 472,157 → 476,724（<code>2a13152</code>）；'
          '建档 5,085（<code>febcd23</code>，sha1 与本机全等）</td></tr>')

CARD420 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-420.md"><b>Round 420</b>\u3000'
           '将五份描述型台账推到 R419 截面：核对单到 165,464（新起 <code>### Round 419</code> 章）、短链总账到 86,759、阅读地图到 128,620、'
           '导航审计到 87,603、对账页到 8,278，五文件一笔落库（<code>2a13152</code>）；建档 5,085（<code>febcd23</code>，sha1 与本机全等）。</a></li>')

CARD419 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-419.md"><b>Round 419</b>\u3000'
           '将 R417、R418 两轮欠下的索引与站点两笔补齐：索引两页到 223,703 与 203,968（<code>effabba</code>）、'
           '站点三页到 179,651 / 21,979 / 84,274（<code>f511aec</code>），<code>map.html</code> 补第 413、414 行、<code>now.html</code> 四卡换 418–415；'
           '十六页合计 521,415 → 523,838；建档 4,787（<code>b04a0b7</code>）。</a></li>')

SEG419 = (' Round 419 将 R417、R418 两轮欠下的索引与站点两笔补齐：索引两页到 223,703 与 203,968（<code>effabba</code>）、'
          '站点三页到 179,651 / 21,979 / 84,274（<code>f511aec</code>），<code>map.html</code> 补第 413、414 行、<code>now.html</code> 四卡换 418–415；'
          '十六页合计 521,415 → 523,838；建档 4,787（<code>b04a0b7</code>）。')

SEG420 = (' Round 420 将五份描述型台账推到 R419 截面：核对单到 165,464（新起 <code>### Round 419</code> 章）、短链总账到 86,759、'
          '阅读地图到 128,620、导航审计到 87,603、对账页到 8,278（<code>2a13152</code>）；建档 5,085（<code>febcd23</code>）；十六页合计仍 523,838。')

EXP = {'map.html': 181061, 'now.html': 21897, 'index.html': 84963}


def build():
    m = MAP.read_text(encoding='utf-8')
    n = NOW.read_text(encoding='utf-8')
    i = IDX.read_text(encoding='utf-8')

    M = m.split('\n')
    N = n.split('\n')
    I = i.split('\n')

    assert len(M) == 672, len(M)
    assert len(N) == 227, len(N)
    assert len(I) == 328, len(I)

    # --- map: sentence first, then rows
    assert M[593].count('表已排到第 414 行') == 1, M[593].count('表已排到第 414 行')
    assert M[593].count('第 414 行是 Round 418 补的，') == 1, M[593].count('第 414 行是 Round 418 补的，')
    M[593] = M[593].replace('表已排到第 414 行', '表已排到第 416 行')
    M[593] = M[593].replace('第 414 行是 Round 418 补的，',
                            '第 414 行是 Round 418 补的，第 415 行是 Round 419 补的，第 416 行是 Round 420 补的，')
    assert '表已排到第 415 行' not in M[593]
    assert M[592].strip() == '</table>', M[592]
    assert M[591].startswith('<tr><td>414</td>'), M[591][:30]
    m2 = '\n'.join(M)
    assert m2.count('<tr><td>415</td>') == 0 and m2.count('<tr><td>416</td>') == 0
    M = M[:592] + [MAP415, MAP416] + M[592:]
    assert M[591].startswith('<tr><td>414</td>') and M[592].startswith('<tr><td>415</td>') and M[593].startswith('<tr><td>416</td>')

    # --- now: cards and ledger sentence
    assert N[106].count('round-418.md') == 1 and N[106].startswith('<li><a class="round"')
    assert N[107].count('round-417.md') == 1 and N[108].count('round-416.md') == 1 and N[109].count('round-415.md') == 1
    assert N[110].strip() == '</ul>', N[110]
    assert N[95].count('round-418.md') == 1, N[95].count('round-418.md')
    assert N[95].count('三百八十三份') == 1
    assert N[95].count('二百六十三条') == 1
    assert N[95].count('二十二万三千七百零三字节') == 1
    assert N[95].count('第 415 行') == 1
    N[95] = (N[95].replace('round-418.md', 'round-420.md')
                  .replace('三百八十三份', '三百八十五份')
                  .replace('二百六十三条', '二百六十五条')
                  .replace('二十二万三千七百零三字节', '二十二万五千三百八十二字节')
                  .replace('第 415 行', '第 417 行'))
    assert N[95].count('round-420.md') == 1 and N[95].count('第 417 行') == 1
    N = N[:106] + [CARD420, CARD419, N[106], N[107]] + N[110:]
    assert N[106].count('round-420.md') == 1 and N[108].count('round-418.md') == 1
    assert N[110].strip() == '</ul>', N[110]

    # --- index: two segments at paragraph tail, then the last line
    assert I[126].endswith('仍 521,415。'), I[126][-20:]
    assert I[126].count('Round 420') == 0 and I[126].count('Round 419') == 0
    I[126] = I[126] + SEG419 + SEG420
    assert I[126].endswith('十六页合计仍 523,838。'), I[126][-24:]
    assert I[128].count('round-418') == 2, I[128].count('round-418')
    assert I[128].count('第 418 轮') == 1
    I[128] = I[128].replace('第 418 轮', '第 420 轮').replace('round-418', 'round-420')
    assert I[128].count('round-420') == 2 and I[128].count('round-418') == 0

    nm = '\n'.join(M)
    nn = '\n'.join(N)
    ni = '\n'.join(I)

    print('map %d -> %d (+%d) rows %d trs %d' % (len(m.encode()), len(nm.encode()), len(nm.encode()) - len(m.encode()), len(M), nm.count('<tr><td>')))
    print('now %d -> %d (+%d) rows %d' % (len(n.encode()), len(nn.encode()), len(nn.encode()) - len(n.encode()), len(N)))
    print('idx %d -> %d (+%d) rows %d' % (len(i.encode()), len(ni.encode()), len(ni.encode()) - len(i.encode()), len(I)))
    print('cards %d / %d' % (len(CARD420.encode()), len(CARD419.encode())))
    print('rows %d / %d' % (len(MAP415.encode()), len(MAP416.encode())))
    assert nm.count('<tr><td>') == 428, nm.count('<tr><td>')
    assert sum(1 for x in M if x.startswith('<tr><td>')) == 304
    return [(MAP, nm), (NOW, nn), (IDX, ni)]


out = build()
if os.environ.get('DRY'):
    print('dry')
else:
    for p, t in out:
        assert len(t.encode()) == EXP[p.name], (p.name, len(t.encode()), EXP[p.name])
        p.write_text(t, encoding='utf-8')
    print('written')
