#!/usr/bin/env python3
"""Round 379：map.html 补第 373、374 行并续表后句；now.html 换四卡与台账句；index.html 续两段。"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'
DRY = os.environ.get('DRY') == '1'

ROW373 = ("<tr><td>373</td><td><code>docs/ci/r377-index.py</code>、<code>docs/ci/r377-site.py</code>、"
          "<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、"
          "<code>map.html</code>、<code>now.html</code>、<code>index.html</code>、"
          "<code>docs/rounds/round-377.md</code></td><td>"
          "补上 R376 之后欠下的索引与站点两笔：索引两页到 183,922 与 182,808、份数句到三百三十八份；"
          "站点两页表后句并成一段，三页到 151,198 / 21,536 / 70,607；"
          "两笔数据落库（<code>5f6217f</code> / <code>853a365</code>）；建档 3,257（<code>b62eed5</code>）"
          "</td></tr>")

ROW374 = ("<tr><td>374</td><td><code>docs/ci/r378-ledger-a.py</code>、<code>docs/ci/r378-ledger-b.py</code>、"
          "<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、"
          "<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、"
          "<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-378.md</code></td><td>"
          "只将五份描述型台账从 R375 截面一步推到 R377：核对单到 121,581、短链总账到 73,686、"
          "阅读地图到 116,365、导航审计到 69,599、对账页到 6,672；"
          "五文件一笔落库（<code>93b589c</code>）；建档 3,005（<code>6e218bc</code>）</td></tr>")

CHAIN_OLD = '第 372 行是 Round 376 补的，落点与一句话'
CHAIN_NEW = '第 372 行是 Round 376 补的，第 373 行是 Round 377 补的，第 374 行是 Round 378 补的，落点与一句话'

LEDGER_OLD = ('<li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，现写到 '
              '<code>round-376.md</code>（R36 起共三百四十份），另有一份主索引和一份 153 起的补记'
              '（二百二十一条、十八万三千九百二十二字节，已排到第 373 行）；')
LEDGER_NEW = ('<li><b>台账</b><span>每十五分钟一轮：<code>docs/rounds</code> 里一轮一份单轮记录，现写到 '
              '<code>round-378.md</code>（R36 起共三百四十二份），另有一份主索引和一份 153 起的补记'
              '（二百二十三条、十八万五千八百零五字节，已排到第 375 行）；')

CARD377 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-377.md">'
           '<b>Round 377</b>　将 R376 之后欠下的索引与站点两笔补齐：索引两页到 183,922 与 182,808'
           '（<code>5f6217f</code>）、站点三页到 151,198 / 21,536 / 70,607（<code>853a365</code>），'
           '<code>map.html</code> 两段表后句并成一段、补第 371、372 行，<code>now.html</code> 四卡换 376–373；'
           '十六页合计 481,275；建档 3,257（<code>b62eed5</code>）。</a></li>')

CARD378 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-378.md">'
           '<b>Round 378</b>　将五份描述型台账从 R375 截面一步推到 R377：核对单到 121,581、短链总账到 73,686、'
           '阅读地图到 116,365、导航审计到 69,599、对账页到 6,672，五文件一笔落库（<code>93b589c</code>）；'
           '建档 3,005（<code>6e218bc</code>）。</a></li>')

LATEST_ADD = (' Round 377 将 R376 之后欠下的索引与站点两笔补齐：索引两页到 183,922 与 182,808'
              '（<code>5f6217f</code>）、站点三页到 151,198 / 21,536 / 70,607（<code>853a365</code>），'
              '<code>map.html</code> 两段表后句并成一段、补第 371、372 行、<code>now.html</code> 四卡换 376–373；'
              '十六页合计 481,275；建档 3,257（<code>b62eed5</code>）。'
              ' Round 378 将五份描述型台账从 R375 截面一步推到 R377：核对单到 121,581、短链总账到 73,686、'
              '阅读地图到 116,365、导航审计到 69,599、对账页到 6,672（<code>93b589c</code>）；'
              '建档 3,005（<code>6e218bc</code>）。')

OLD_TAIL = ('    分轮记录见第 376 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
            'round-376.md">round-376</a>。')
NEW_TAIL = ('    分轮记录见第 378 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/'
            'round-378.md">round-378</a>。')


def main():
    mt = MAP.read_text()
    nt = NOW.read_text()
    it = IDX.read_text()

    assert mt.count('表已排到第') == 1, 'map 表后句不止一处'
    assert mt.count(CHAIN_OLD) == 1, 'map 链尾锚不唯一'
    assert mt.count('<tr><td>372</td>') == 1, 'map 末行锚不唯一'
    assert nt.count(LEDGER_OLD) == 1, 'now 台账句锚不唯一'
    assert nt.count('round-376.md') == 2, 'now 里 round-376 的枚数变了'
    assert it.count(LATEST_ADD[:20]) == 0, '首页已含新段'
    assert it.count(OLD_TAIL) == 1, '首页尾句对不上'
    assert it.count('round-376.md') == 1, '首页里 round-376 的枚数变了'

    M = mt.split('\n')
    k = next(i for i, l in enumerate(M) if l.startswith('<tr><td>372</td>'))
    assert M[k + 1].startswith('    </table>'), 'map 末行之后不是闭合标签'
    M[k + 1:k + 1] = [ROW373, ROW374]
    for i, l in enumerate(M):
        if CHAIN_OLD in l:
            M[i] = l.replace(CHAIN_OLD, CHAIN_NEW)
            break
    mt_new = '\n'.join(M)

    nt_new = nt.replace(LEDGER_OLD, LEDGER_NEW)

    N = nt_new.split('\n')
    cards = [i for i, l in enumerate(N) if 'class="round" href' in l]
    assert len(cards) == 4, 'now 卡片不是四张'
    assert N[cards[0]].find('round-376.md') > 0 and N[cards[3]].find('round-373.md') > 0, 'now 四卡顺序不对'
    del N[cards[3]]
    del N[cards[2]]
    N.insert(cards[0], CARD378)
    N.insert(cards[0] + 1, CARD377)
    nt_new = '\n'.join(N)

    I = it.split('\n')
    q = next(i for i, l in enumerate(I) if ' <b>Latest:</b> ' in l)
    assert LATEST_ADD[:22] not in I[q], 'Latest 段已含新内容'
    I[q] = I[q] + LATEST_ADD
    r = next(i for i, l in enumerate(I) if OLD_TAIL in l)
    assert I[r] == OLD_TAIL, '尾句整行不止一句'
    I[r] = NEW_TAIL
    it_new = '\n'.join(I)

    assert mt_new.count('表已排到第') == 1 and mt_new.count(CHAIN_NEW) == 1, 'map 链尾未续上'
    assert mt_new.count('<tr><td>373</td>') == 1 and mt_new.count('<tr><td>374</td>') == 1, 'map 新行未落'
    assert mt_new.count('<tr><td>') == mt.count('<tr><td>') + 2, 'map 行数不对'
    assert nt_new.count(LEDGER_NEW) == 1 and nt_new.count('round-378.md') == 2, 'now 台账句未换'
    assert len([l for l in nt_new.split('\n') if 'class="round" href' in l]) == 4, 'now 卡片不是四张'
    assert nt_new.count('round-374.md') == 0 and nt_new.count('round-373.md') == 0, 'now 旧卡未删净'
    assert it_new.count('Round 377') == 1 and it_new.count('Round 378') == 1, '首页新段未落'
    assert it_new.count(NEW_TAIL) == 1 and it_new.count(OLD_TAIL) == 0, '首页尾句未换'
    assert it_new.count('round-378.md') == 1 and it_new.count('round-376.md') == 0, '首页新档案名的枚数不对'
    assert mt_new.endswith('\n') and nt_new.endswith('\n') and it_new.endswith('\n'), '尾换行丢了'

    print('map  %d -> %d (+%d)' % (len(mt.encode()), len(mt_new.encode()), len(mt_new.encode()) - len(mt.encode())))
    print('now  %d -> %d (+%d)' % (len(nt.encode()), len(nt_new.encode()), len(nt_new.encode()) - len(nt.encode())))
    print('idx  %d -> %d (+%d)' % (len(it.encode()), len(it_new.encode()), len(it_new.encode()) - len(it.encode())))
    print('三页合计 %d, 十六页合计 %d' % (len(mt_new.encode()) + len(nt_new.encode()) + len(it_new.encode()),
                                   481275 + (len(mt_new.encode()) - len(mt.encode()))
                                   + (len(nt_new.encode()) - len(nt.encode()))
                                   + (len(it_new.encode()) - len(it.encode()))))

    if not DRY:
        MAP.write_text(mt_new)
        NOW.write_text(nt_new)
        IDX.write_text(it_new)


main()
