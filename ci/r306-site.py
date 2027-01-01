import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MAP = os.path.join(ROOT, 'map.html')
NOW = os.path.join(ROOT, 'now.html')
IDX = os.path.join(ROOT, 'index.html')

MAP_ROW_304 = '<tr><td>304</td><td><code>docs/rounds/index-tail.md</code>'
MAP_ROW_305 = '<tr><td>305</td><td>'

MAP_P_OLD = '表已排到第 304 行'
MAP_P_NEW = '表已排到第 305 行'
MAP_NOTE_OLD = '第 304 行是 Round 305 补的，落点与一句话都取自各轮自己的档案'
MAP_NOTE_NEW = '第 304 行是 Round 305 补的，第 305 行是 Round 306 补的，落点与一句话都取自各轮自己的档案'

NEW_MAP_ROW = (
    '<tr><td>305</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
    '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-305.md</code>、<code>docs/ci/</code>、'
    '<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
    '<td>索引两页接上第 304 行、补记页到 97,276、主索引 111,106、份数句到二百六十九份；'
    '站点三页一笔到 88,076 / 21,845 / 32,217，Now 四卡换 301–304、台账句到一百五十五条、'
    '九万七千二百七十六字节，now 反而短了 33 字节；四份描述型台账分两支收口到十六页合计 380,072；建档 3,136；'
    '三处错落在核对单：表行数按公式自推错一位、一字之差补丁字节全等只能读字验、反向瘦身不是回归</td></tr>'
)

NOW_LEDGER_OLD = (
    '现写到 <code>round-304.md</code>（R36 起共二百六十九份），'
    '另有一份主索引和一份 153 起的补记（一百五十五条、九万七千二百七十六字节，已排到第 304 行）'
)
NOW_LEDGER_NEW = (
    '现写到 <code>round-305.md</code>（R36 起共二百七十份），'
    '另有一份主索引和一份 153 起的补记（一百五十六条、九万八千六百一十八字节，已排到第 305 行）'
)

CARD_305 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-305.md">'
    '<b>Round 305</b>\u3000索引两页接上第 304 行、份数句到二百六十九份（<code>57ad4f2</code>）；'
    '站点三页一笔到 88,076 / 21,845 / 32,217（<code>5db4f3f</code>）；'
    '四份描述型台账分两支收口到 380,072（<code>e8bcf86</code> / <code>ee7ecde</code>）；'
    '建档 3,136（<code>5f2a030</code>）；另记一错：表行数先读页面里已有的那个。</li>'
)

IDX_TAIL_ANCHOR = '三字节对一字节。'
IDX_TAIL_ADD = (
    '三字节对一字节。 R305 站点一笔（`5db4f3f`）：map 接上第 304 行、到 88,076，'
    'now 四卡换 301–304、到 21,845，首页 `Latest` 补 R304 一段、到 32,217，十六页合计 380,072；'
    '主页索引两页接上第 304 行、到 97,276 与 111,106（`57ad4f2`），'
    '四份描述型台账分两支收口（`e8bcf86` / `ee7ecde`），建档 3,136（`5f2a030`）；第六节轮次表补第 304 行。'
    '另记：表行数不是自己再推一遍——上一轮页面里已经写着的那个数才对；'
    '一字之差时改前改后字节可能全等，`git ls-tree` 看不出，得 `git show` 读字。'
)

IDX_LINK_OLD = '分轮记录见第 304 轮'
IDX_LINK_NEW = '分轮记录见第 305 轮'
IDX_LINK_PATH_OLD = 'docs/rounds/round-304.md">round-304</a>'
IDX_LINK_PATH_NEW = 'docs/rounds/round-305.md">round-305</a>'


def one(s, anchor):
    n = s.count(anchor)
    if n != 1:
        raise SystemExit('anchor %r hit %d' % (anchor, n))
    return s.index(anchor)


def do_map():
    s = open(MAP, encoding='utf-8').read()
    i = one(s, MAP_ROW_304)
    j = s.index('\n', i)
    nxt = s[j + 1:j + 13]
    if not nxt.startswith('    </table>'):
        raise SystemExit('map row 304 next line is %r' % nxt)
    s = s[:j + 1] + NEW_MAP_ROW + '\n' + s[j + 1:]
    if s.count(MAP_ROW_305) != 1:
        raise SystemExit('map row 305 count bad')
    one(s, MAP_P_OLD)
    s = s.replace(MAP_P_OLD, MAP_P_NEW)
    one(s, MAP_NOTE_OLD)
    s = s.replace(MAP_NOTE_OLD, MAP_NOTE_NEW)
    return s


def do_now():
    s = open(NOW, encoding='utf-8').read()
    one(s, NOW_LEDGER_OLD)
    s = s.replace(NOW_LEDGER_OLD, NOW_LEDGER_NEW)
    L = s.split('\n')
    hits = [i for i, l in enumerate(L) if l.startswith('<li><a class="round" href=')]
    if len(hits) != 4:
        raise SystemExit('card lines hit %d' % len(hits))
    if not L[hits[0]].startswith('<li><a class="round" href=') or 'round-303.md' not in L[hits[0]]:
        raise SystemExit('first card is not 303')
    if 'round-304.md' not in L[hits[1]]:
        raise SystemExit('second card is not 304')
    old_301 = L[hits[3]]
    if 'round-301.md' not in old_301:
        raise SystemExit('fourth card is not 301')
    if 'round-302.md' not in L[hits[2]]:
        raise SystemExit('third card is not 302')
    block = [CARD_305, L[hits[1]], L[hits[0]], L[hits[2]]]
    L[hits[0]:hits[3] + 1] = block
    s = '\n'.join(L)
    if s.count('round-301.md') != 0:
        raise SystemExit('301 card still there')
    if s.count('<b>Round 305</b>') != 1 or s.count('round-305.md') != 2:
        raise SystemExit('305 card count bad')
    return s


def do_idx():
    s = open(IDX, encoding='utf-8').read()
    one(s, IDX_TAIL_ANCHOR)
    s = s.replace(IDX_TAIL_ANCHOR, IDX_TAIL_ADD)
    one(s, IDX_LINK_OLD)
    s = s.replace(IDX_LINK_OLD, IDX_LINK_NEW)
    one(s, IDX_LINK_PATH_OLD)
    s = s.replace(IDX_LINK_PATH_OLD, IDX_LINK_PATH_NEW)
    return s


def main():
    m = do_map()
    n = do_now()
    i = do_idx()
    if os.environ.get('DRY'):
        print(len(m.encode('utf-8')), len(n.encode('utf-8')), len(i.encode('utf-8')))
        sys.exit(0)
    open(MAP, 'w', encoding='utf-8').write(m)
    open(NOW, 'w', encoding='utf-8').write(n)
    open(IDX, 'w', encoding='utf-8').write(i)
    print('ok')


main()
