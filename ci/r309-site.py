import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def write(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


MAP_ROW = '<tr><td>308</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-308.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 307 行、补记页到 101,341、主索引 114,610、份数句到二百七十二份；站点三页一笔到 90,877 / 21,807 / 34,038，Now 四卡换 304–307、台账句到一百五十八条、十万一千三百四十一字节，now 反长了 9 字节；四份描述型台账分两支收口到十六页合计 384,656；建档 3,042；这一轮干跑里逮住一处顺序坑：同一行里两处都含同一档案名，先换前一处、后一处的锚串就没了，须将两段合成一整串一次换</td></tr>'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-308.md"><b>Round 308</b>\u3000索引两页接上第 307 行、份数句到二百七十二份（<code>14dd4be</code>）；站点三页一笔到 90,877 / 21,807 / 34,038（<code>1339f48</code>）；四份描述型台账分两支收口到 384,656（<code>2cff7ce</code> / <code>691ecdf</code>）；建档 3,042（<code>a097feb</code>）；另记一法：同一行两处同名，两段合成一整串一次换。</li>'

LATEST = ' R308 站点一笔（`1339f48`）：map 接上第 307 行、到 90,877，now 四卡换 304–307、到 21,807，首页 `Latest` 补 R307 一段、到 34,038，十六页合计 384,656；主页索引两页接上第 307 行、到 101,341 与 114,610（`14dd4be`），四份描述型台账分两支收口（`2cff7ce` / `691ecdf`），建档 3,042（`a097feb`）；第六节轮次表补第 307 行。另记：同一行里两处同名，先将两段合成一整串一次换——先换前一处，后一处的锚串就没了，计数归零，干跑就停在那一行上。'

# map.html
s = read('map.html')
L = s.split('\n')
hit = [i for i, l in enumerate(L) if l.startswith('<tr><td>307</td>')]
assert len(hit) == 1, hit
i = hit[0]
assert L[i + 1][:13].startswith('    </table>'), repr(L[i + 1][:13])
L.insert(i + 1, MAP_ROW)
j = [k for k, l in enumerate(L) if '表已排到第 307 行' in l]
assert len(j) == 1, j
k = j[0]
old = '第 307 行是 Round 308 补的，落点与一句话都取自'
assert L[k].count(old) == 1
L[k] = L[k].replace(old, '第 307 行是 Round 308 补的，第 308 行是 Round 309 补的，落点与一句话都取自').replace('表已排到第 307 行', '表已排到第 308 行')
assert '表已排到第 308 行' in L[k]
s_map = '\n'.join(L)

# now.html
s = read('now.html')
L = s.split('\n')
d = 'round-304.md'
hit = [i for i, l in enumerate(L) if d in l]
assert len(hit) == 1, hit
keep = [l for l in L if d not in l]
assert len(keep) == len(L) - 1
L = keep
first = [i for i, l in enumerate(L) if 'class="round" href' in l]
assert len(first) == 3, first
L.insert(first[0], CARD)
s2 = '\n'.join(L)
old_led = '<code>round-307.md</code>（R36 起共二百七十二份）'
assert s2.count(old_led) == 1, s2.count(old_led)
s2 = s2.replace(old_led, '<code>round-308.md</code>（R36 起共二百七十三份）')
old_num = '一百五十八条、十万一千三百四十一字节，已排到第 307 行'
assert s2.count(old_num) == 1, s2.count(old_num)
s2 = s2.replace(old_num, '一百五十九条、十万二千七百二十字节，已排到第 308 行')
s_now = s2

# index.html
s = read('index.html')
L = s.split('\n')
assert '比先换字再数全页稳。' in L[126]
L[126] = L[126] + LATEST
assert L[127].startswith('    十六页的正文都还在')
L[128] = '    分轮记录见第 308 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-308.md">round-308</a>。'
assert L[128].count('round-308') == 2
s_index = '\n'.join(L)

print('map', len(read('map.html').encode()), '->', len(s_map.encode()))
print('now', len(read('now.html').encode()), '->', len(s_now.encode()))
print('index', len(read('index.html').encode()), '->', len(s_index.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

write('map.html', s_map)
write('now.html', s_now)
write('index.html', s_index)
