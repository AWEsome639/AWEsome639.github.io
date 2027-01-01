import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MAP_ROW = (
    '<tr><td>351</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、'
    '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
    '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
    '<code>docs/rounds/round-351.md</code>、<code>docs/rounds/sums-audit.md</code>、'
    '<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td>'
    '<td>索引两页接上第 350 行、补记页到 160,007、主索引到 166,292、份数句到三百一十六份；'
    '站点三页一笔到 135,626 / 22,089 / 60,371，Now 四卡换 350–347、台账句到二百零二条、十六万零七字节；'
    '四份描述型台账按逐页现量收口到十六页合计 456,020；建档 4,597；对账页表末补 R351 一行；'
    '两段表后句连着第三十轮一起推（351 与 350）；'
    '这一轮一处坑：补记页数据行只住四个管道、表头仍是五个，照表头写断言必红</td></tr>'
)

P1_OLD_HEAD = '表已排到第 350 行，'
P1_NEW_HEAD = '表已排到第 351 行，'
P1_OLD_TAIL = '第 350 行是 Round 351 补的，'
P1_NEW_TAIL = '第 350 行是 Round 351 补的，第 351 行是 Round 352 补的，'

P2_OLD_HEAD = '表已排到第 349 行，'
P2_NEW_HEAD = '表已排到第 350 行，'
P2_OLD_TAIL = '第 349 行是 Round 350 补的，'
P2_NEW_TAIL = '第 349 行是 Round 350 补的，第 350 行是 Round 351 补的，'

NOW_CARD = (
    '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-351.md">'
    '<b>Round 351</b>\u3000索引两页接上第 350 行、份数句到三百一十五份（<code>5c5286d</code>）；'
    '站点三页一笔到 135,626 / 22,089 / 60,371（<code>8479ce2</code>）；'
    '四份描述型台账按现量收口到 456,020（<code>f2ad297</code> / <code>41aa3ee</code>）；'
    '建档 4,597（<code>aeb1f9d</code>）与对账页表末一行（<code>4332b62</code>）；'
    '补记页数据行只四个管道、表头五个，断言照表头写必红。</li>'
)

IDX_TAIL = (
    ' R351 将站点三页与四份台账再推一轮：map 补第 350 行、两段表后句一起推到 350 与 349，'
    'now 四卡换 350–347、台账句到 `round-350.md`，首页这一段补上一行，'
    '十六页合计从 454,143 到 456,020（`8479ce2`）。'
    '另记：补记页的数据行自 R348 起是三列写法、只住四个管道，表头仍是五个，'
    '照表头写计数断言必红。'
)

# ---------- map.html ----------
p = ROOT / 'map.html'
s = p.read_text()
assert s.endswith('\n')
old_map = len(s.encode())
assert old_map == 135626, old_map
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('<tr><td>350</td>')]
assert len(i) == 1, i
j = i[0]
assert len(L[j].encode()) == 1072
assert L[j + 1].startswith('    </table>')
L.insert(j + 1, MAP_ROW)
assert sum(1 for l in L if l.startswith('<tr><td>')) == 239
assert '\n'.join(L).count('<tr><td>') == 363

# 两段表后句：按行号分开改
cand = [k for k, l in enumerate(L) if l.startswith('    <p style="margin-top:14px">表已排到第')]
assert len(cand) == 2, cand
k1, k2 = cand
assert L[k1].count(P1_OLD_HEAD) == 1 and L[k1].count(P1_OLD_TAIL) == 1, 'p1 anchor'
assert L[k2].count(P2_OLD_HEAD) == 1 and L[k2].count(P2_OLD_TAIL) == 1, 'p2 anchor'
len1a, len2a = len(L[k1].encode()), len(L[k2].encode())
L[k1] = L[k1].replace(P1_OLD_HEAD, P1_NEW_HEAD).replace(P1_OLD_TAIL, P1_NEW_TAIL)
L[k2] = L[k2].replace(P2_OLD_HEAD, P2_NEW_HEAD).replace(P2_OLD_TAIL, P2_NEW_TAIL)
print('map p1', len1a, '->', len(L[k1].encode()), ' p2', len2a, '->', len(L[k2].encode()))
out = '\n'.join(L)
assert out.count('表已排到第 351 行') == 1
assert out.count('表已排到第 350 行') == 1
assert out.count('第 351 行是 Round 352 补的') == 1
assert out.count('<table') == 4 and out.count('</table>') == 4
assert out.endswith('\n')
print('map.html', old_map, '->', len(out.encode()), 'row', len(MAP_ROW.encode()))

# ---------- now.html ----------
q = ROOT / 'now.html'
t = q.read_text()
assert t.endswith('\n')
old_now = len(t.encode())
assert old_now == 22089, old_now
N = t.split('\n')
assert N[95].count('round-350.md') == 1
assert N[95].count('三百一十五份') == 1
assert N[95].count('二百零一条') == 1
assert N[95].count('十五万九千零三字节') == 1
assert N[95].count('第 350 行') == 1
len95a = len(N[95].encode())
N[95] = (N[95]
         .replace('round-350.md', 'round-351.md')
         .replace('三百一十五份', '三百一十六份')
         .replace('二百零一条', '二百零二条')
         .replace('十五万九千零三字节', '十六万零七字节')
         .replace('第 350 行', '第 351 行'))
print('now L95', len95a, '->', len(N[95].encode()))

cards = [k for k, l in enumerate(N) if 'class="round"' in l]
assert len(cards) == 4, cards
assert N[cards[0]].count('round-350.md') == 1
N.insert(cards[0], NOW_CARD)
# 删掉被挤掉的 347 那张：按完整 href 过滤
drop = 'round-347.md'
before = len(N)
N = [l for l in N if not (l.startswith('<li><a class="round" href=') and drop in l)]
assert len(N) == before - 1
out2 = '\n'.join(N)
chk = [l for l in out2.split('\n') if 'class="round"' in l]
assert len(chk) == 4
names = [l.split('rounds/')[1][:9] for l in chk]
assert names == ['round-351', 'round-350', 'round-349', 'round-348'], names
assert out2.endswith('\n')
print('now.html', old_now, '->', len(out2.encode()), 'card', len(NOW_CARD.encode()), 'drop', 551)

# ---------- index.html ----------
r = ROOT / 'index.html'
u = r.read_text()
assert u.endswith('\n')
old_idx = len(u.encode())
assert old_idx == 60371, old_idx
I = u.split('\n')
assert I[126].startswith('    <b>Latest:</b> ')
assert I[126].endswith('只能读字核对。')
assert u.count('round-349') == 0
assert u.count('round-350') == 2
I[126] = I[126] + IDX_TAIL
assert I[128].startswith('    分轮记录见第 350 轮 ')
assert I[128].count('round-350') == 2
I[128] = I[128].replace('第 350 轮', '第 351 轮').replace('round-350', 'round-351')
out3 = '\n'.join(I)
assert out3.count('round-350') == 1
assert out3.count('round-351') == 2
assert out3.endswith('\n')
print('index.html', old_idx, '->', len(out3.encode()), 'tail', len(IDX_TAIL.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

p.write_text(out)
q.write_text(out2)
r.write_text(out3)
