# -*- coding: utf-8 -*-
"""Round 415 · 站点笔：map.html 补第 409、410 行，now.html 四卡与台账句，index.html 续 R413、R414 两段。"""
import io
import os
import sys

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


R409 = ('<tr><td>409</td><td><code>docs/ci/r413-index.py</code>、<code>docs/ci/r413-site.py</code>、'
        '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
        '<code>docs/rounds/round-413.md</code>、<code>map.html</code>、<code>now.html</code>、'
        '<code>index.html</code></td><td>将 R411、R412 两轮欠下的索引与站点两笔补齐：'
        '索引两页到 217,839 与 200,612（<code>30d8464</code>）、站点三页到 174,848 / 21,774 / 81,947'
        '（<code>d8a025f</code>），补第 407、408 行；建档 5,031（<code>7c10c60</code>）；'
        '十六页合计 514,537 → 516,503；表后句那一改因锚走位静默跳过，留到下一轮收口</td></tr>')

R410 = ('<tr><td>410</td><td><code>docs/ci/r414-ledger-a.py</code>、<code>docs/ci/r414-ledger-b.py</code>、'
        '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
        '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
        '<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-414.md</code>、'
        '<code>ci/r414-mapfix.py</code>、<code>map.html</code></td>'
        '<td>将五份描述型台账推到 R413 截面：核对单到 158,558（新起 <code>### Round 413</code> 章）、'
        '短链总账到 85,069、阅读地图到 126,798、导航审计到 84,960、对账页到 8,059（<code>7a1f46f</code>）；'
        '另补一支 <code>map.html</code> 修正，将表后句推到第 408 行并续链尾两行（<code>dc93760</code>，174,916）；'
        '建档 5,666（<code>f1385c5</code>）；十六页合计 516,503 → 516,571</td></tr>')

C413 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
        'round-413.md"><b>Round 413</b>\u3000将 R411、R412 两轮欠下的索引与站点两笔补齐：'
        '索引两页到 217,839 与 200,612（<code>30d8464</code>）、站点三页到 174,848 / 21,774 / 81,947'
        '（<code>d8a025f</code>），<code>map.html</code> 补第 407、408 行、<code>now.html</code> 四卡换 412–409；'
        '十六页合计 514,537 → 516,503；建档 5,031（<code>7c10c60</code>）。</a></li>')

C414 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
        'round-414.md"><b>Round 414</b>\u3000将五份描述型台账推到 R413 截面：核对单到 158,558'
        '（新起 <code>### Round 413</code> 章）、短链总账到 85,069、阅读地图到 126,798、'
        '导航审计到 84,960、对账页到 8,059，五文件一笔落库（<code>7a1f46f</code>）；'
        '另补一支 <code>map.html</code> 修正将表后句推到第 408 行（<code>dc93760</code>）；'
        '建档 5,666（<code>f1385c5</code>）。</a></li>')

SEG1 = (' Round 413 将 R411、R412 两轮欠下的索引与站点两笔补齐：索引两页到 217,839 与 200,612'
        '（<code>30d8464</code>）、站点三页到 174,848 / 21,774 / 81,947（<code>d8a025f</code>），'
        '<code>map.html</code> 补第 407、408 行、<code>now.html</code> 四卡换 412–409；'
        '十六页合计 514,537 → 516,503；建档 5,031（<code>7c10c60</code>）。')

SEG2 = (' Round 414 将五份描述型台账推到 R413 截面：核对单到 158,558、短链总账到 85,069、'
        '阅读地图到 126,798、导航审计到 84,960、对账页到 8,059（<code>7a1f46f</code>），'
        '另补一支 <code>map.html</code> 修正将表后句推到第 408 行（<code>dc93760</code>）；'
        '建档 5,666（<code>f1385c5</code>）；十六页合计 516,503 → 516,571。')

TAIL_OLD = '第 408 行是 Round 412 补的，'
TAIL_NEW = TAIL_OLD + '第 409 行是 Round 413 补的，第 410 行是 Round 414 补的，'


def main():
    dry = os.environ.get('DRY') == '1'
    m = rd(MAP)
    n = rd(NOW)
    i = rd(IDX)
    assert nb(m) == 174916, nb(m)
    assert nb(n) == 21774, nb(n)
    assert nb(i) == 81947, nb(i)
    M = m.split('\n')
    N = n.split('\n')
    I = i.split('\n')
    assert len(M) == 666 and len(N) == 227 and len(I) == 328, (len(M), len(N), len(I))
    tbl = [k for k in range(len(M)) if M[k] == '    </table>']
    assert len(tbl) == 4 and tbl[-1] == 586, tbl
    cap = [k for k in range(len(M)) if '表已排到第' in M[k]]
    assert len(cap) == 1 and cap[0] == 587, cap
    assert M[584].startswith('<tr><td>407</td>') and M[585].startswith('<tr><td>408</td>'), (M[584][:30], M[585][:30])
    assert M[587].startswith('    <p style="margin-top:14px">表已排到第 408 行'), M[587][:60]
    assert m.count(TAIL_OLD) == 1, m.count(TAIL_OLD)
    assert M.count('<tr><td>409</td>') == 0 and M.count('<tr><td>410</td>') == 0
    assert N[95].count('round-412.md') == 1 and N[95].count('三百七十七份') == 1, N[95][:40]
    assert N[95].count('二百五十七条') == 1 and N[95].count('二十一万七千八百三十九字节') == 1, N[95][:40]
    assert N[95].count('第 409 行') == 1, N[95][:40]
    assert N[106].count('round-412.md') == 1 and N[107].count('round-411.md') == 1
    assert N[110] == '    </ul>', N[110]
    assert I[126].endswith('十六页合计仍 514,537。'), I[126][-40:]
    assert I[128].count('round-412') == 2, I[128]

    M2 = list(M)
    M2[587] = M2[587].replace('表已排到第 408 行', '表已排到第 410 行')
    M2[587] = M2[587].replace(TAIL_OLD, TAIL_NEW)
    assert M2[587] != M[587]
    M2 = M2[:586] + [R409, R410] + M2[586:]
    m2 = '\n'.join(M2)
    assert '表已排到第 410 行' in m2 and m2.count(TAIL_NEW) == 1

    s = N[95]
    s = s.replace('round-412.md', 'round-414.md')
    s = s.replace('三百七十七份', '三百七十九份')
    s = s.replace('二百五十七条', '二百五十九条')
    s = s.replace('二十一万七千八百三十九字节', '二十一万九千八百七十五字节')
    s = s.replace('第 409 行', '第 411 行')
    N2 = N[:106] + [C414, C413, N[106], N[107]] + N[110:]
    N2[95] = s
    n2 = '\n'.join(N2)
    assert n2.count('round-414.md') == 2, n2.count('round-414.md')
    assert n2.count('三百七十九份') == 1 and n2.count('二十一万九千八百七十五字节') == 1

    I2 = list(I)
    I2[126] = I2[126] + SEG1 + SEG2
    I2[128] = I2[128].replace('第 412 轮', '第 414 轮').replace('round-412', 'round-414')
    i2 = '\n'.join(I2)
    assert i2.count('round-414') == 2 and i2.count('第 414 轮') == 1

    print('map     %d -> %d (%+d) rows %d -> %d' % (174916, nb(m2), nb(m2) - 174916, len(M), len(M2)))
    print('now     %d -> %d (%+d) rows %d -> %d' % (21774, nb(n2), nb(n2) - 21774, len(N), len(N2)))
    print('index   %d -> %d (%+d)' % (81947, nb(i2), nb(i2) - 81947))
    print('R409 %d, R410 %d, C413 %d, C414 %d, SEG1 %d, SEG2 %d, TAILEXT %d'
          % (nb(R409), nb(R410), nb(C413), nb(C414), nb(SEG1), nb(SEG2), nb(TAIL_NEW) - nb(TAIL_OLD)))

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


EXPECT_MAP = 176498
EXPECT_NOW = 21849
EXPECT_IDX = 82701

if __name__ == '__main__':
    main()
