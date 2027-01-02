# -*- coding: utf-8 -*-
"""Round 411 · 站点笔：map.html 补第 405、406 行，now.html 四卡换 410–407，index.html 续两段。"""
import io
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
MP = os.path.join(ROOT, 'map.html')
NW = os.path.join(ROOT, 'now.html')
IX = os.path.join(ROOT, 'index.html')


def rd(p):
    with io.open(p, encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    with io.open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(s)


def nb(s):
    return len(s.encode('utf-8'))


R405 = ('<tr><td>405</td><td><code>docs/ci/r409-index.py</code>、<code>docs/ci/r409-site.py</code>、'
        '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
        '<code>docs/rounds/round-409.md</code>、<code>map.html</code>、<code>now.html</code>、'
        '<code>index.html</code></td><td>将 R407、R408 两轮欠下的索引与站点两笔补齐：'
        '索引两页到 214,047 与 198,549（<code>11c6025</code>）、'
        '站点三页到 172,236 / 21,733 / 80,600（<code>03bd91e</code>），补第 403、404 行；'
        '建档 4,805（<code>ef33362</code>，后订正到 4,939）；十六页合计 510,565 → 512,503</td></tr>')

R406 = ('<tr><td>406</td><td><code>docs/ci/r410-ledger-a.py</code>、<code>docs/ci/r410-ledger-b.py</code>、'
        '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
        '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
        '<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-410.md</code></td><td>'
        '只将五份描述型台账对齐到 R409 截面：核对单到 153,925（新起 <code>### Round 409</code> 章）、'
        '短链总账到 83,718、阅读地图到 125,490、导航审计到 83,188、对账页到 7,840；'
        '五文件一笔落库（<code>f19ef80</code>）；建档 4,571（<code>3cff89a</code>）</td></tr>')

C410 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-410.md">'
        '<b>Round 410</b>　将五份描述型台账对齐到 R409 截面：核对单到 153,925（新起 '
        '<code>### Round 409</code> 章）、短链总账到 83,718、阅读地图到 125,490、导航审计到 83,188、'
        '对账页到 7,840，五文件一笔落库（<code>f19ef80</code>）；建档 4,571（<code>3cff89a</code>）。</a></li>')

C409 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-409.md">'
        '<b>Round 409</b>　将 R407、R408 两轮欠下的索引与站点两笔补齐：索引两页到 214,047 与 198,549'
        '（<code>11c6025</code>）、站点三页到 172,236 / 21,733 / 80,600（<code>03bd91e</code>），'
        '<code>map.html</code> 补第 403、404 行、<code>now.html</code> 四卡换 408–405；'
        '十六页合计 510,565 → 512,503；建档 4,805（<code>ef33362</code>，后订正到 4,939）。</a></li>')

SEG409 = (' Round 409 将 R407、R408 两轮欠下的索引与站点两笔补齐：索引两页到 214,047 与 198,549'
          '（<code>11c6025</code>）、站点三页到 172,236 / 21,733 / 80,600（<code>03bd91e</code>），'
          '<code>map.html</code> 补第 403、404 行、<code>now.html</code> 四卡换 408–405；'
          '十六页合计 510,565 → 512,503；建档 4,805（<code>ef33362</code>，R410 订正到 4,939）。')

SEG410 = (' Round 410 将五份描述型台账对齐到 R409 截面：核对单到 153,925、短链总账到 83,718、'
          '阅读地图到 125,490、导航审计到 83,188、对账页到 7,840（<code>f19ef80</code>）；'
          '建档 4,571（<code>3cff89a</code>）；十六页合计仍 512,503。')

OLD_LEDGER = ('      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，'
              '现写到 <code>round-408.md</code>（R36 起共三百七十二份），另有一份主索引和一份 153 起的补记'
              '（二百五十三条、二十一万四千零四十七字节，已排到第 405 行）；主台账从 Round 1 记到 Round 35，'
              '拆分计划已经写在索引的末尾。</span></li>')
NEW_LEDGER = ('      <li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，'
              '现写到 <code>round-410.md</code>（R36 起共三百七十四份），另有一份主索引和一份 153 起的补记'
              '（二百五十五条、二十一万五千九百三十四字节，已排到第 407 行）；主台账从 Round 1 记到 Round 35，'
              '拆分计划已经写在索引的末尾。</span></li>')

OLD_LAST = ('    分轮记录见第 408 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
            'round-408.md">round-408</a>。')
NEW_LAST = ('    分轮记录见第 410 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
            'round-410.md">round-410</a>。')

EXPECT_MAP = 173575
EXPECT_NOW = 21756
EXPECT_IX = 81272


def main():
    dry = os.environ.get('DRY') == '1'
    m = rd(MP)
    n = rd(NW)
    x = rd(IX)
    assert nb(m) == 172236, nb(m)
    assert nb(n) == 21733, nb(n)
    assert nb(x) == 80600, nb(x)
    M = m.split('\n')
    N = n.split('\n')
    X = x.split('\n')
    assert len(M) == 662 and len(N) == 227 and len(X) == 328, (len(M), len(N), len(X))
    assert M[580].startswith('<tr><td>403</td>'), M[580][:30]
    assert M[581].startswith('<tr><td>404</td>'), M[581][:30]
    assert M[582] == '    </table>', repr(M[582])
    assert M[583].startswith('    <p style="margin-top:14px">表已排到第 404 行，'), M[583][:60]
    # 只有末处那段表后句带这一句
    assert m.count('表已排到第 404 行') == 1, m.count('表已排到第 404 行')
    assert m.count('第 403 行是 Round 407 补的，第 404 行是 Round 408 补的，落点') == 1
    assert N[95] == OLD_LEDGER, ('ledger line', nb(N[95]), N[95][:40])
    assert N[106].count('round-408.md">') == 1 and N[107].count('round-407.md">') == 1
    assert N[108].count('round-406.md">') == 1 and N[109].count('round-405.md">') == 1
    assert N[110].lstrip() == '</ul>', repr(N[110])
    assert X[126].endswith('建档 3,475（<code>bbe182b</code>）。'), X[126][-40:]
    assert X[128] == OLD_LAST, (nb(X[128]), X[128][:40])
    assert n.count('round-409.md') == 0 and x.count('round-409.md') == 0

    # map：两行插在第 404 行之后；表后句先改句首数字，再续链尾
    line583 = M[583].replace('表已排到第 404 行', '表已排到第 406 行')
    assert line583 != M[583]
    line583b = line583.replace(
        '第 403 行是 Round 407 补的，第 404 行是 Round 408 补的，落点',
        '第 403 行是 Round 407 补的，第 404 行是 Round 408 补的，'
        '第 405 行是 Round 409 补的，第 406 行是 Round 410 补的，落点')
    assert line583b.count('第 405 行是 Round 409 补的') == 1
    M2 = M[:582] + [R405, R406, M[582], line583b] + M[584:]
    m2 = '\n'.join(M2)

    # now：台账句、四卡换 410–407
    N2 = N[:95] + [NEW_LEDGER] + N[96:106] + [C410, C409, N[106], N[107]] + N[110:]
    n2 = '\n'.join(N2)

    # index：Latest 尾续两段、末行换轮号
    X2 = X[:]
    X2[126] = X2[126] + SEG409 + SEG410
    X2[128] = NEW_LAST
    x2 = '\n'.join(X2)

    print('map  %d -> %d (%+d)' % (172236, nb(m2), nb(m2) - 172236))
    print('now  %d -> %d (%+d)' % (21733, nb(n2), nb(n2) - 21733))
    print('idx  %d -> %d (%+d)' % (80600, nb(x2), nb(x2) - 80600))
    print('rows map %d, now %d, idx %d' % (len(M2), len(N2), len(X2)))
    print('R405 %d R406 %d C410 %d C409 %d SEG %d' % (nb(R405), nb(R406), nb(C410), nb(C409), nb(SEG409) + nb(SEG410)))
    print('now cards: 410,409,408,407 ->', all(s in n2 for s in ('round-410.md', 'round-409.md', 'round-408.md', 'round-407.md')),
          'old gone:', n2.count('round-406.md') == 0 and n2.count('round-405.md') == 0)
    if dry:
        print('DRY, no write')
        return
    assert nb(m2) == EXPECT_MAP, nb(m2)
    assert nb(n2) == EXPECT_NOW, nb(n2)
    assert nb(x2) == EXPECT_IX, nb(x2)
    wr(MP, m2)
    wr(NW, n2)
    wr(IX, x2)
    print('written')


if __name__ == '__main__':
    main()
