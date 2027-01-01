import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

ROW = '<tr><td>353</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-353.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 352 行、补记页到 161,295、主索引到 167,753、份数句到三百一十七份；站点三页一笔到 137,768 / 22,083 / 61,387，Now 四卡换 352–349、台账句到二百零三条、十六万一千二百九十五字节；四份描述型台账按逐页现量收口到十六页合计 459,172；建档 4,933；对账页表末补 R353 一行；两段表后句连着第三十二轮一起推（353 与 352）；这一轮两处坑：份数句与合计常数都猜小（真值三枚与两枚）；首页新段没引旧名、归零断言真值就是零</td></tr>'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-353.md"><b>Round 353</b>\u3000索引两页接上第 352 行、份数句到三百一十七份（<code>bf19a79</code>）；站点三页一笔到 137,768 / 22,083 / 61,387（<code>2a3ce53</code>）；四份描述型台账按现量收口到 459,172（<code>7e1ad33</code> / <code>cc3dfc3</code>）；建档 4,933（<code>fc18204</code>）与对账页表末一行（<code>3306b49</code>）；建档表里的合计另追一小片修正（<code>49d2518</code>）。</li>'

OLD_LEDGER = '现写到 <code>round-352.md</code>（R36 起共三百一十七份），另有一份主索引和一份 153 起的补记（二百零三条、十六万一千二百九十五字节，已排到第 352 行）'
NEW_LEDGER = '现写到 <code>round-353.md</code>（R36 起共三百一十八份），另有一份主索引和一份 153 起的补记（二百零四条、十六万二千七百字节，已排到第 353 行）'

TAIL_SEG = ' R353 六笔照旧：索引两页接上第 352 行、补记页到 161,295、主索引到 167,753（`bf19a79`）；站点三页一笔到 137,768 / 22,083 / 61,387，`map.html` 补上第 352 行、Now 四卡换 352–349（`2a3ce53`）；四份描述型台账按现量收口到 459,172（`7e1ad33` / `cc3dfc3`）；建档 4,933（`fc18204`）与对账页表末一行（`3306b49`），另追一小片修正把建档表里的合计改成 5,431 与 +73（`49d2518`）。另记：「三百一十六份」与 `457,460` 两处常数都猜小，真值分别三枚与两枚；首页新段这次没引旧名，归零断言真值就是零。'

# ---------- map.html ----------
s = MAP.read_text()
assert s.endswith('\n')
m0 = len(s.encode())
assert m0 == 137768, m0
L = s.split('\n')
assert len(L) == 611
assert sum(1 for x in L if x.startswith('<tr><td>')) == 240
assert s.count('<tr><td>') == 364
assert s.count('<table') == 4 and s.count('</table>') == 4
i = 529
assert L[i].startswith('<tr><td>352</td>')
assert len(L[i].encode()) == 1030
assert L[i + 1] == '    </table>'
assert s.count('第 352 行是 Round 353 补的') == 1
L.insert(i + 1, ROW)
ue = [k for k, x in enumerate(L) if x.startswith('    <p style="margin-top:14px">表已排到第')]
assert len(ue) == 2, ue
a, b = ue
assert L[a].startswith('    <p style="margin-top:14px">表已排到第 352 行，')
assert L[b].startswith('    <p style="margin-top:14px">表已排到第 351 行，')
L[a] = L[a].replace('表已排到第 352 行，', '表已排到第 353 行，', 1).replace('第 352 行是 Round 353 补的，落点', '第 352 行是 Round 353 补的，第 353 行是 Round 354 补的，落点', 1)
L[b] = L[b].replace('表已排到第 351 行，', '表已排到第 352 行，', 1).replace('第 351 行是 Round 352 补的，落点', '第 351 行是 Round 352 补的，第 352 行是 Round 353 补的，落点', 1)
mt = '\n'.join(L)
m1 = len(mt.encode())
print('map', m0, '->', m1, 'row', len(ROW.encode()))
assert mt.count('表已排到第 353 行，') == 1
assert mt.count('表已排到第 352 行，') == 1
assert mt.count('第 353 行是 Round 354 补的') == 1
assert mt.count('第 352 行是 Round 353 补的') == 2
assert sum(1 for x in L if x.startswith('<tr><td>')) == 241
assert mt.count('<tr><td>') == 365
assert mt.count('<table') == 4 and mt.count('</table>') == 4
assert len(L) == 612

# ---------- now.html ----------
n = NOW.read_text()
assert n.endswith('\n')
n0 = len(n.encode())
assert n0 == 22083, n0
N = n.split('\n')
assert len(N) == 227
assert [k for k, x in enumerate(N) if x.strip() == '<ul class="now">'] == [91, 105, 186]
assert len(N[95].encode()) == 406
assert n.count(OLD_LEDGER) == 1
assert n.count('round-353.md') == 0
N[95] = N[95].replace(OLD_LEDGER, NEW_LEDGER, 1)
k = 105
assert N[k + 1].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-352.md">')
N.insert(k + 1, CARD)
DROP = 'https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-349.md'
N = [x for x in N if DROP not in x]
seq = []
for x in N[k + 1: k + 5]:
    assert x.startswith('<li><a class="round"'), x[:60]
    seq.append(x.split('rounds/')[1][:9])
assert seq == ['round-353', 'round-352', 'round-351', 'round-350'], seq
assert N[k + 5].strip() == '</ul>'
nt = '\n'.join(N)
n1 = len(nt.encode())
print('now', n0, '->', n1, 'card', len(CARD.encode()))
assert len(N) == 227
assert nt.count(OLD_LEDGER) == 0
assert nt.count('二百零四条') == 1
assert nt.count('十六万二千七百字节') == 1
assert nt.count('round-353.md') == 2
assert nt.count('round-349.md') == 0

# ---------- index.html ----------
q = IDX.read_text()
assert q.endswith('\n')
q0 = len(q.encode())
assert q0 == 61387, q0
Q = q.split('\n')
assert len(Q) == 328
assert Q[126].startswith('    <b>Latest:</b> ')
assert Q[126].endswith('只有 `cmp` 抓得到。')
assert q.count('round-351') == 0
assert q.count('round-352') == 2
assert q.count('round-353') == 0
Q[126] = Q[126] + TAIL_SEG
assert Q[128] == '    分轮记录见第 351 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-352.md">round-352</a>。'
Q[128] = '    分轮记录见第 352 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-353.md">round-353</a>。'
qt = '\n'.join(Q)
q1 = len(qt.encode())
print('index', q0, '->', q1, 'seg', len(TAIL_SEG.encode()))
assert len(Q) == 328
assert qt.count('round-352') == 0
assert qt.count('round-353') == 2
assert qt.count('459,172') == 1

print('sixteen-page delta', m1 - m0, n1 - n0, q1 - q0, (m1 - m0) + (n1 - n0) + (q1 - q0), 'total', 459172 + (m1 - m0) + (n1 - n0) + (q1 - q0))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(mt)
NOW.write_text(nt)
IDX.write_text(qt)
