import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def write(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


MAP_ROW = (
    '<tr><td>307</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/round-307.md</code>、<code>docs/ci/</code>、<code>map.html</code>、'
    '<code>now.html</code>、<code>index.html</code></td>'
    '<td>索引两页接上第 306 行、补记页到 100,053、主索引 113,573、份数句到二百七十一份；'
    '站点三页一笔到 89,968 / 21,798 / 33,484，Now 四卡换 303–306、台账句到一百五十七条、'
    '十万零五十三字节，now 又短了 9 字节；四份描述型台账分两支收口到十六页合计 383,184；'
    '建档 2,836；这一轮没有新错，只把一条做法写进核对单：一页里同名文件出现两次时，改行、不数总数</td></tr>'
)

NOW_CARD = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-307.md">'
    '<b>Round 307</b>\u3000索引两页接上第 306 行、份数句到二百七十一份（<code>1b6b0f6</code>）；'
    '站点三页一笔到 89,968 / 21,798 / 33,484（<code>2838fe5</code>）；'
    '四份描述型台账分两支收口到 383,184（<code>5f7beba</code> / <code>d8433c3</code>）；'
    '建档 2,836（<code>dc38396</code>）；另记一法：同名文件改行、不数总数。</li>'
)

NOW_LEDGER_OLD = (
    '<code>round-306.md</code>（R36 起共二百七十一份），另有一份主索引和一份 153 起的补记'
    '（一百五十七条、十万零五十三字节，已排到第 306 行）'
)
NOW_LEDGER_NEW = (
    '<code>round-307.md</code>（R36 起共二百七十二份），另有一份主索引和一份 153 起的补记'
    '（一百五十八条、十万一千三百四十一字节，已排到第 307 行）'
)

IDX_ANCHOR = '计数不能一律要求为一。'
IDX_ADD = (
    ' R307 站点一笔（`2838fe5`）：map 接上第 306 行、到 89,968，now 四卡换 303–306、到 21,798，'
    '首页 `Latest` 补 R306 一段、到 33,484，十六页合计 383,184；主页索引两页接上第 306 行、'
    '到 100,053 与 113,573（`1b6b0f6`），四份描述型台账分两支收口（`5f7beba` / `d8433c3`），'
    '建档 2,836（`dc38396`）；第六节轮次表补第 306 行。'
    '另记：一页里同名文件出现两次时，改行、不数总数——删旧卡写成整行过滤、再断言恰少一行，'
    '比先换字再数全页稳。'
)

# --- map.html ---
p = 'map.html'
s = read(p)
L = s.split('\n')
hit = [i for i, l in enumerate(L) if l.startswith('<tr><td>306</td>')]
assert len(hit) == 1, hit
j = hit[0]
assert L[j + 1][:13].startswith('    </table>'), repr(L[j + 1][:40])
L.insert(j + 1, MAP_ROW)
s = '\n'.join(L)
assert s.count(MAP_ROW) == 1
assert s.count('表已排到第 306 行') == 1
s = s.replace('表已排到第 306 行', '表已排到第 307 行')
assert s.count('第 306 行是 Round 307 补的，落点与一句话') == 1
s = s.replace(
    '第 306 行是 Round 307 补的，落点与一句话',
    '第 306 行是 Round 307 补的，第 307 行是 Round 308 补的，落点与一句话',
)
write(p, s)

# --- now.html ---
p = 'now.html'
s = read(p)
assert s.count(NOW_LEDGER_OLD) == 1
s = s.replace(NOW_LEDGER_OLD, NOW_LEDGER_NEW)
L = s.split('\n')
assert len([l for l in L if 'round-303.md' in l]) == 1
keep = [l for l in L if 'round-303.md' not in l]
assert len(keep) == len(L) - 1
L = keep
hit = [i for i, l in enumerate(L) if l.startswith('<li><a class="round" href=') and 'round-306.md' in l]
assert len(hit) == 1, hit
L.insert(hit[0], NOW_CARD)
s = '\n'.join(L)
assert s.count(NOW_CARD) == 1
assert s.count('round-303.md') == 0
write(p, s)

# --- index.html ---
p = 'index.html'
s = read(p)
assert s.count(IDX_ANCHOR) == 1
s = s.replace(IDX_ANCHOR, IDX_ANCHOR + IDX_ADD)
assert s.count('分轮记录见第 306 轮 ') == 1
s = s.replace('分轮记录见第 306 轮 ', '分轮记录见第 307 轮 ')
assert s.count('docs/rounds/round-306.md">round-306</a>。') == 1
s = s.replace('docs/rounds/round-306.md">round-306</a>。', 'docs/rounds/round-307.md">round-307</a>。')
write(p, s)

tot = 0
for q in ('map.html', 'now.html', 'index.html'):
    n = len(read(q).encode())
    tot += n
    print(q, n)
print('three', tot)
if os.environ.get('DRY'):
    sys.exit(0)
