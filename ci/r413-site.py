# -*- coding: utf-8 -*-
"""Round 413 · 站点笔：map.html 补第 407、408 行，now.html 四卡与台账句，index.html 续 R411、R412 两段。"""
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


R407 = ('<tr><td>407</td><td><code>docs/ci/r411-index.py</code>、<code>docs/ci/r411-site.py</code>、'
        '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
        '<code>docs/rounds/round-411.md</code>、<code>map.html</code>、<code>now.html</code>、'
        '<code>index.html</code></td><td>将 R409、R410 两轮欠下的索引与站点两笔补齐：'
        '索引两页到 215,934 与 199,573（<code>484a76e</code>）、站点三页到 173,575 / 21,756 / 81,272'
        '（<code>03420be</code>），补第 405、406 行；建档 5,005（<code>16da84f</code>，后订正到 5,008）；'
        '十六页合计 512,503 → 514,537</td></tr>')

R408 = ('<tr><td>408</td><td><code>docs/ci/r412-ledger-a.py</code>、<code>docs/ci/r412-ledger-b.py</code>、'
        '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
        '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
        '<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-412.md</code></td>'
        '<td>将五份描述型台账对齐到 R411 截面：核对单到 156,156（新起 <code>### Round 411</code> 章）、'
        '短链总账到 84,410、阅读地图到 126,088、导航审计到 83,964、对账页到 7,913（<code>2a9ae44</code>）；'
        '建档 5,439（<code>0de563b</code>）；十六页合计仍 514,537</td></tr>')

C412 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
        'round-412.md"><b>Round 412</b>\u3000将五份描述型台账推到 R411 截面：核对单到 156,156'
        '（新起 <code>### Round 411</code> 章）、短链总账到 84,410、阅读地图到 126,088、'
        '导航审计到 83,964、对账页到 7,913，五文件一笔落库（<code>2a9ae44</code>）；'
        '建档 5,439（<code>0de563b</code>）。</a></li>')

C411 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
        'round-411.md"><b>Round 411</b>\u3000将 R409、R410 两轮欠下的索引与站点两笔补齐：'
        '索引两页到 215,934 与 199,573（<code>484a76e</code>）、站点三页到 173,575 / 21,756 / 81,272'
        '（<code>03420be</code>），<code>map.html</code> 补第 405、406 行、<code>now.html</code> 四卡换 410–407；'
        '十六页合计 512,503 → 514,537；建档 5,005（<code>16da84f</code>，后订正到 5,008）。</a></li>')

SEG1 = (' Round 411 将 R409、R410 两轮欠下的索引与站点两笔补齐：索引两页到 215,934 与 199,573'
        '（<code>484a76e</code>）、站点三页到 173,575 / 21,756 / 81,272（<code>03420be</code>），'
        '<code>map.html</code> 补第 405、406 行、<code>now.html</code> 四卡换 410–407；'
        '十六页合计 512,503 → 514,537；建档 5,005（<code>16da84f</code>，R412 前后订正到 5,008）。')

SEG2 = (' Round 412 将五份描述型台账推到 R411 截面：核对单到 156,156、短链总账到 84,410、'
        '阅读地图到 126,088、导航审计到 83,964、对账页到 7,913（<code>2a9ae44</code>）；'
        '建档 5,439（<code>0de563b</code>）；十六页合计仍 514,537。')

TAIL_OLD = '第 405 行是 Round 409 补的，第 406 行是 Round 410 补的，'
TAIL_NEW = TAIL_OLD + '第 407 行是 Round 411 补的，第 408 行是 Round 412 补的，'


def main():
    dry = os.environ.get('DRY') == '1'
    m = rd(MAP)
    n = rd(NOW)
    i = rd(IDX)
    assert nb(m) == 173575, nb(m)
    assert nb(n) == 21756, nb(n)
    assert nb(i) == 81272, nb(i)
    M = m.split('\n')
    N = n.split('\n')
    I = i.split('\n')
    assert len(M) == 664 and len(N) == 227 and len(I) == 328, (len(M), len(N), len(I))
    assert M[582].startswith('<tr><td>405</td>'), M[582][:30]
    assert M[583].startswith('<tr><td>406</td>'), M[583][:30]
    assert M[584] == '    </table>', M[584][:20]
    assert M[585].startswith('    <p style="margin-top:14px">表已排到第 406 行'), M[585][:60]
    assert M[585].count(TAIL_OLD) == 1, M[585].count(TAIL_OLD)
    assert M.count('<tr><td>407</td>') == 0 and M.count('<tr><td>408</td>') == 0
    assert N[95].count('round-410.md') == 1 and N[95].count('二百五十五条') == 1, N[95][:40]
    assert N[95].count('二十一万五千九百三十四字节') == 1, N[95][:40]
    assert N[95].count('第 407 行') == 1, N[95][:40]
    assert N[106].count('round-410.md') == 1 and N[107].count('round-409.md') == 1
    assert N[110] == '    </ul>', N[110]
    assert I[126].endswith('十六页合计仍 512,503。'), I[126][-40:]
    assert I[128].count('round-410') == 2, I[128]

    M2 = M[:584] + [R407, R408] + M[584:]
    M2[586] = M2[586].replace('表已排到第 406 行', '表已排到第 408 行')
    M2[586] = M2[586].replace(TAIL_OLD, TAIL_NEW)
    m2 = '\n'.join(M2)

    N2 = list(N)
    s = N2[95]
    s = s.replace('round-410.md', 'round-412.md')
    s = s.replace('三百七十四份', '三百七十七份')
    s = s.replace('二百五十五条', '二百五十七条')
    s = s.replace('二十一万五千九百三十四字节', '二十一万七千八百三十九字节')
    s = s.replace('第 407 行', '第 409 行')
    N2[95] = s
    N2 = N2[:106] + [C412, C411, N[106], N[107]] + N2[110:]
    n2 = '\n'.join(N2)

    I2 = list(I)
    I2[126] = I2[126] + SEG1 + SEG2
    I2[128] = I2[128].replace('第 410 轮', '第 412 轮').replace('round-410', 'round-412')
    i2 = '\n'.join(I2)

    print('map     %d -> %d (%+d) rows %d -> %d' % (173575, nb(m2), nb(m2) - 173575, len(M), len(M2)))
    print('now     %d -> %d (%+d) rows %d -> %d' % (21756, nb(n2), nb(n2) - 21756, len(N), len(N2)))
    print('index   %d -> %d (%+d)' % (81272, nb(i2), nb(i2) - 81272))
    print('R407 %d, R408 %d, C412 %d, C411 %d, SEG1 %d, SEG2 %d'
          % (nb(R407), nb(R408), nb(C412), nb(C411), nb(SEG1), nb(SEG2)))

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


EXPECT_MAP = 174848
EXPECT_NOW = 21774
EXPECT_IDX = 81947

if __name__ == '__main__':
    main()
