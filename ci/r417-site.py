# -*- coding: utf-8 -*-
"""Round 417 · 站点笔：map.html 补第 411、412 行，now.html 四卡与台账句，index.html 续 R415、R416 两段。"""
import io
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

MAP = os.path.join(ROOT, 'map.html')
NOW = os.path.join(ROOT, 'now.html')
IDX = os.path.join(ROOT, 'index.html')


def rd(p):
    with io.open(p, encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    with io.open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(s)


def nb(s):
    return len(s.encode('utf-8'))


R411 = ('<tr><td>411</td><td><code>docs/ci/r415-index.py</code>、<code>docs/ci/r415-site.py</code>、'
        '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
        '<code>docs/rounds/round-415.md</code>、<code>map.html</code>、<code>now.html</code>、'
        '<code>index.html</code></td><td>将 R413、R414 两轮欠下的索引与站点两笔补齐：'
        '索引两页到 219,875 与 201,755（<code>1699682</code>）、站点三页到 176,498 / 21,849 / 82,701'
        '（<code>c30ca6c</code>），补第 409、410 行；建档 4,266（<code>92da7f7</code>）；'
        '十六页合计 516,571 → 518,982；头版载荷将「表里已有一行 409」当真，干跑即红</td></tr>')

R412 = ('<tr><td>412</td><td><code>docs/ci/r416-ledger-a.py</code>、<code>docs/ci/r416-ledger-b.py</code>、'
        '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
        '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
        '<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/r416-fix.py</code>、'
        '<code>docs/rounds/round-415.md</code>、<code>docs/rounds/round-416.md</code></td>'
        '<td>将五份描述型台账推到 R415 截面：核对单到 160,728（新起 <code>### Round 415</code> 章）、'
        '短链总账到 85,611、阅读地图到 127,418、导航审计到 85,839、对账页到 8,132（<code>9f9f0a1</code>）；'
        '另补一支订正，将 <code>round-415.md</code> 的四卡表述由 415–412 改为 414–411'
        '（<code>b1a1c00</code>，4,668）；建档 4,201（<code>bd439e7</code>）；十六页合计仍 518,982</td></tr>')

C416 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
        'round-416.md"><b>Round 416</b>\u3000将五份描述型台账推到 R415 截面：核对单到 160,728'
        '（新起 <code>### Round 415</code> 章）、短链总账到 85,611、阅读地图到 127,418、'
        '导航审计到 85,839、对账页到 8,132，五文件一笔落库（<code>9f9f0a1</code>）；'
        '另补一支订正将 <code>round-415.md</code> 的四卡表述改为 414–411（<code>b1a1c00</code>）；'
        '建档 4,201（<code>bd439e7</code>）。</a></li>')

C415 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
        'round-415.md"><b>Round 415</b>\u3000将 R413、R414 两轮欠下的索引与站点两笔补齐：'
        '索引两页到 219,875 与 201,755（<code>1699682</code>）、站点三页到 176,498 / 21,849 / 82,701'
        '（<code>c30ca6c</code>），<code>map.html</code> 补第 409、410 行、<code>now.html</code> 四卡换 414–411；'
        '十六页合计 516,571 → 518,982；建档 4,266（<code>92da7f7</code>）。</a></li>')

SEG1 = (' Round 415 将 R413、R414 两轮欠下的索引与站点两笔补齐：索引两页到 219,875 与 201,755'
        '（<code>1699682</code>）、站点三页到 176,498 / 21,849 / 82,701（<code>c30ca6c</code>），'
        '<code>map.html</code> 补第 409、410 行、<code>now.html</code> 四卡换 414–411；'
        '十六页合计 516,571 → 518,982；建档 4,266（<code>92da7f7</code>）。')

SEG2 = (' Round 416 将五份描述型台账推到 R415 截面：核对单到 160,728、短链总账到 85,611、'
        '阅读地图到 127,418、导航审计到 85,839、对账页到 8,132（<code>9f9f0a1</code>），'
        '另补一支订正将 <code>round-415.md</code> 的四卡表述改为 414–411（<code>b1a1c00</code>）；'
        '建档 4,201（<code>bd439e7</code>）；十六页合计仍 518,982。')

TAIL_OLD = '第 410 行是 Round 414 补的，'
TAIL_NEW = TAIL_OLD + '第 411 行是 Round 415 补的，第 412 行是 Round 416 补的，'


def main():
    dry = os.environ.get('DRY') == '1'
    m = rd(MAP)
    n = rd(NOW)
    i = rd(IDX)
    assert nb(m) == 176498, nb(m)
    assert nb(n) == 21849, nb(n)
    assert nb(i) == 82701, nb(i)
    M = m.split('\n')
    N = n.split('\n')
    I = i.split('\n')
    assert len(M) == 668 and len(N) == 227 and len(I) == 328, (len(M), len(N), len(I))
    tbl = [k for k in range(len(M)) if M[k] == '    </table>']
    assert len(tbl) == 4 and tbl[-1] == 588, tbl
    cap = [k for k in range(len(M)) if '表已排到第' in M[k]]
    assert len(cap) == 1 and cap[0] == 589, cap
    assert M[586].startswith('<tr><td>409</td>') and M[587].startswith('<tr><td>410</td>'), (M[586][:30], M[587][:30])
    assert M[589].startswith('    <p style="margin-top:14px">表已排到第 410 行'), M[589][:60]
    assert m.count(TAIL_OLD) == 1, m.count(TAIL_OLD)
    assert M.count('<tr><td>411</td>') == 0 and M.count('<tr><td>412</td>') == 0
    assert N[95].count('round-414.md') == 1 and N[95].count('三百七十九份') == 1, N[95][:40]
    assert N[95].count('二百五十九条') == 1 and N[95].count('二十一万九千八百七十五字节') == 1, N[95][:40]
    assert N[95].count('第 411 行') == 1, N[95][:40]
    assert N[106].count('round-414.md') == 1 and N[107].count('round-413.md') == 1
    assert N[110] == '    </ul>', N[110]
    assert I[126].endswith('十六页合计 516,503 → 516,571。'), I[126][-40:]
    assert I[128].count('round-414') == 2, I[128]

    M2 = list(M)
    M2[589] = M2[589].replace('表已排到第 410 行', '表已排到第 412 行')
    M2[589] = M2[589].replace(TAIL_OLD, TAIL_NEW)
    assert M2[589] != M[589]
    M2 = M2[:588] + [R411, R412] + M2[588:]
    m2 = '\n'.join(M2)
    assert '表已排到第 412 行' in m2 and m2.count(TAIL_NEW) == 1
    assert m2.split('\n')[588] == R411 and m2.split('\n')[590] == '    </table>'

    s = N[95]
    s = s.replace('round-414.md', 'round-416.md')
    s = s.replace('三百七十九份', '三百八十一份')
    s = s.replace('二百五十九条', '二百六十一条')
    s = s.replace('二十一万九千八百七十五字节', '二十二万一千八百七十三字节')
    s = s.replace('第 411 行', '第 413 行')
    N2 = N[:106] + [C416, C415, N[106], N[107]] + N[110:]
    N2[95] = s
    n2 = '\n'.join(N2)
    assert n2.count('round-416.md') == 2, n2.count('round-416.md')
    assert n2.count('三百八十一份') == 1 and n2.count('二十二万一千八百七十三字节') == 1
    assert n2.count('第 413 行') == 1

    I2 = list(I)
    I2[126] = I2[126] + SEG1 + SEG2
    I2[128] = I2[128].replace('第 414 轮', '第 416 轮').replace('round-414', 'round-416')
    i2 = '\n'.join(I2)
    assert i2.count('round-416') == 2 and i2.count('第 416 轮') == 1

    print('map     %d -> %d (%+d) rows %d -> %d' % (176498, nb(m2), nb(m2) - 176498, len(M), len(M2)))
    print('now     %d -> %d (%+d) rows %d -> %d' % (21849, nb(n2), nb(n2) - 21849, len(N), len(N2)))
    print('index   %d -> %d (%+d)' % (82701, nb(i2), nb(i2) - 82701))
    print('R411 %d, R412 %d, C416 %d, C415 %d, SEG1 %d, SEG2 %d, TAILEXT %d'
          % (nb(R411), nb(R412), nb(C416), nb(C415), nb(SEG1), nb(SEG2), nb(TAIL_NEW) - nb(TAIL_OLD)))

    if dry:
        print('DRY, no write')
        return
    assert nb(m2) == EXPECT_MAP, nb(m2)
    assert nb(n2) == EXPECT_NOW, nb(n2)
    assert nb(i2) == EXPECT_IDX, nb(i2)
    wr(MAP, m2)
    wr(NOW, n2)
    wr(IDX, i2)
    print('written')


EXPECT_MAP = 178090
EXPECT_NOW = 21936
EXPECT_IDX = 83455

if __name__ == '__main__':
    main()
