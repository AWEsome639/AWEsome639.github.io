import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

NL = chr(10)

MAP_IN = (198237, '2978e482b6a3')
NOW_IN = (21800, '99dbe231c0b1')
IDX_IN = (93497, '9b9564f2fe57')

MAP_OUT = 199672
NOW_OUT = 21835
IDX_OUT = 94228

R441_MAP = (
    '<tr><td>441</td><td><code>ci/r445-site.py</code>、<code>docs/ci/r445-index.py</code>、'
    '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/rounds/round-445.md</code>、<code>map.html</code>、<code>now.html</code>、'
    '<code>index.html</code></td><td>将索引与站点两笔同做、末者建档：索引两页到 245,991 与 '
    '218,535、份数句到四百零六份，站点三页到 198,237 / 21,800 / 93,497'
    '（<code>57ecf5a</code>），<code>map.html</code> 补第 439、440 行、'
    '<code>now.html</code> 四卡换 444–441；十六页合计 549,270 → 551,468；'
    '建档 7,345（<code>a2dc07c</code> 经 <code>4ba960a</code> 订正）</td></tr>'
)

R442_MAP = (
    '<tr><td>442</td><td><code>docs/ci/r446-ledgers-a.py</code>、'
    '<code>docs/ci/r446-ledgers-b.py</code>、<code>docs/publish-checks.md</code>、'
    '<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、'
    '<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、'
    '<code>docs/rounds/round-446.md</code></td><td>将五份描述型台账对齐到 R445 截面：'
    '核对单到 205,041（新起 <code>### Round 445</code> 章）、短链总账到 94,989、'
    '阅读地图到 136,512、导航审计到 97,817、对账页到 9,227，五份合计 538,766 → 543,586'
    '（<code>5008ed3</code>、<code>5464b8a</code>）；建档 7,659（<code>3f37b44</code>）</td></tr>'
)

CARD_446 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/'
    'docs/rounds/round-446.md"><b>Round 446</b>　将五份描述型台账推到 R445 截面：'
    '核对单到 205,041（新起 <code>### Round 445</code> 章）、短链总账到 94,989、'
    '阅读地图到 136,512、导航审计到 97,817、对账页到 9,227，五份合计 538,766 → 543,586'
    '（<code>5008ed3</code>、<code>5464b8a</code>）；建档 7,659（<code>3f37b44</code>）。'
    '</a></li>'
)

CARD_445 = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/'
    'docs/rounds/round-445.md"><b>Round 445</b>　将索引与站点两笔同做、末者建档：'
    '索引两页到 245,991 与 218,535（<code>1336f12</code>）、站点三页到 '
    '198,237 / 21,800 / 93,497（<code>57ecf5a</code>），<code>map.html</code> 补第 439、440 行、'
    '<code>now.html</code> 四卡换 444–441；十六页合计 549,270 → 551,468；'
    '建档 7,345（<code>a2dc07c</code> 经 <code>4ba960a</code> 订正）。</a></li>'
)

LATEST_TAIL = (
    ' Round 445 将索引与站点两笔同做、末者建档：索引两页到 245,991 与 218,535'
    '（<code>1336f12</code>）、站点三页到 198,237 / 21,800 / 93,497'
    '（<code>57ecf5a</code>），<code>map.html</code> 补第 439、440 行、'
    '<code>now.html</code> 四卡换 444–441；十六页合计 549,270 → 551,468；'
    '建档 7,345（<code>a2dc07c</code> 经 <code>4ba960a</code> 订正）。 Round 446 '
    '将五份描述型台账推到 R445 截面：核对单到 205,041（新起 <code>### Round 445</code> 章）、'
    '短链总账到 94,989、阅读地图到 136,512、导航审计到 97,817、对账页到 9,227'
    '（<code>5008ed3</code>、<code>5464b8a</code>）；建档 7,659（<code>3f37b44</code>）；'
    '十六页合计仍 551,468。'
)

NOW_SWAPS = [
    ('<code>round-444.md</code>', '<code>round-446.md</code>', 1),
    ('共四百零九份', '共四百一十一份', 1),
    ('二百八十九条', '二百九十一条', 1),
    ('二十四万五千九百九十一字节', '二十四万七千六百三十九字节', 1),
    ('第 441 行', '第 443 行', 1),
]


def check(path, want):
    raw = path.read_bytes()
    size = len(raw)
    got = hashlib.sha1(raw).hexdigest()[:12]
    if size != want[0] or got != want[1]:
        print('IN mismatched for', path.name, size, got, 'want', want)
        sys.exit(1)
    return raw.decode('utf-8')


def build_map(text):
    lines = text.split(NL)
    if len(lines) != 698:
        print('map element count changed:', len(lines))
        sys.exit(1)
    if not lines[616].startswith('<tr><td>439</td>'):
        print('map[616] is not the round 439 row')
        sys.exit(1)
    if not lines[617].startswith('<tr><td>440</td>'):
        print('map[617] is not the round 440 row')
        sys.exit(1)
    if lines[618].strip() != '</table>':
        print('map[618] is not the closing table tag')
        sys.exit(1)
    note = lines[619]
    if note.count('表已排到第 440 行') != 1:
        print('map note head not found exactly once')
        sys.exit(1)
    if note.count('第 440 行是 Round 444 补的') != 1:
        print('map note tail not found exactly once')
        sys.exit(1)
    lines[619] = note.replace('表已排到第 440 行', '表已排到第 442 行').replace(
        '第 440 行是 Round 444 补的',
        '第 440 行是 Round 444 补的，第 441 行是 Round 445 补的，第 442 行是 Round 446 补的',
    )
    lines.insert(618, R441_MAP)
    lines.insert(619, R442_MAP)
    return NL.join(lines)


def build_now(text):
    lines = text.split(NL)
    if len(lines) != 227:
        print('now element count changed:', len(lines))
        sys.exit(1)
    if not lines[106].startswith('<li><a class="round" href="https://github.com/AWEsome639/'
                                 'AWEsome639/blob/main/docs/rounds/round-444.md">'):
        print('now[106] is not the round 444 card')
        sys.exit(1)
    if not lines[109].startswith('<li><a class="round" href="https://github.com/AWEsome639/'
                                 'AWEsome639/blob/main/docs/rounds/round-441.md">'):
        print('now[109] is not the round 441 card')
        sys.exit(1)
    if lines[110].strip() != '</ul>':
        print('now[110] is not the closing list tag')
        sys.exit(1)
    del lines[109]
    del lines[108]
    lines.insert(106, CARD_446)
    lines.insert(107, CARD_445)
    line = lines[95]
    for old, new, want in NOW_SWAPS:
        if line.count(old) != want:
            print('now ledger sentence: count of', old, 'is', line.count(old))
            sys.exit(1)
        line = line.replace(old, new)
    lines[95] = line
    return NL.join(lines)


def build_idx(text):
    lines = text.split(NL)
    if len(lines) != 328:
        print('index element count changed:', len(lines))
        sys.exit(1)
    if not lines[126].rstrip().endswith('十六页合计仍 549,270。'):
        print('index[126] does not end with the round 444 total')
        sys.exit(1)
    lines[126] = lines[126] + LATEST_TAIL
    if lines[128].count('第 444 轮') != 1 or lines[128].count('round-444') != 2:
        print('index[128] is not the round 444 pointer line')
        sys.exit(1)
    lines[128] = lines[128].replace('第 444 轮', '第 446 轮').replace('round-444', 'round-446')
    return NL.join(lines)


def main():
    map_text = check(MAP, MAP_IN)
    now_text = check(NOW, NOW_IN)
    idx_text = check(IDX, IDX_IN)
    map_bytes = build_map(map_text).encode('utf-8')
    now_bytes = build_now(now_text).encode('utf-8')
    idx_bytes = build_idx(idx_text).encode('utf-8')
    print('map', len(map_bytes), hashlib.sha1(map_bytes).hexdigest()[:12])
    print('now', len(now_bytes), hashlib.sha1(now_bytes).hexdigest()[:12])
    print('idx', len(idx_bytes), hashlib.sha1(idx_bytes).hexdigest()[:12])
    if os.environ.get('DRY') == '1':
        return
    if (len(map_bytes) != MAP_OUT or len(now_bytes) != NOW_OUT
            or len(idx_bytes) != IDX_OUT):
        print('OUT size mismatched:', len(map_bytes), len(now_bytes), len(idx_bytes))
        sys.exit(1)
    MAP.write_bytes(map_bytes)
    NOW.write_bytes(now_bytes)
    IDX.write_bytes(idx_bytes)
    print('written')


main()
