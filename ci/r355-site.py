import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

ROW = '<tr><td>354</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-354.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 353 行、补记页到 162,700、主索引到 169,186、份数句到三百一十八份；站点三页一笔到 138,862 / 22,082 / 62,016，Now 四卡换 353–350、台账句到二百零四条、十六万二千七百字节；四份描述型台账按逐页现量收口到十六页合计 460,894；建档 5,113；对账页表末补 R354 一行；两段表后句连着第三十三轮一起推（354 与 353）；这一轮三处坑：份数句与合计常数都猜小、归零断言本轮真值就是零、建档表里的合计初写 5,503 与 +72 而真值是 5,504 与 +73</td></tr>'

CARD = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-354.md"><b>Round 354</b>\u3000索引两页接上第 353 行、份数句到三百一十八份（<code>d0dd6f2</code>）；站点三页一笔到 138,862 / 22,082 / 62,016（<code>0afd6d0</code>）；四份描述型台账按现量收口到 460,894（<code>fb02771</code> / <code>ddb3bf0</code>）；建档 5,113（<code>17472a9</code>）与对账页表末一行（<code>3742d66</code>，同笔把建档表里的合计改成 5,504 与 +73）。</li>'

OLD_LEDGER = '现写到 <code>round-353.md</code>（R36 起共三百一十八份），另有一份主索引和一份 153 起的补记（二百零四条、十六万二千七百字节，已排到第 353 行）'
NEW_LEDGER = '现写到 <code>round-354.md</code>（R36 起共三百一十九份），另有一份主索引和一份 153 起的补记（二百零五条、十六万三千九百八十一字节，已排到第 354 行）'

TAIL_SEG = ' R354 六笔照旧：索引两页接上第 353 行、补记页到 162,700、主索引到 169,186（`d0dd6f2`）；站点三页一笔到 138,862 / 22,082 / 62,016，`map.html` 补上第 353 行、Now 四卡换 353–350（`0afd6d0`）；四份描述型台账按现量收口到 460,894（`fb02771` / `ddb3bf0`）；建档 5,113（`17472a9`）与对账页表末一行（`3742d66`），同笔把建档表里的合计改成 5,504 与 +73。另记：份数句与合计常数仍猜小，真值三枚与两枚；归零断言本轮真值就是零。'

s = MAP.read_text()
assert s.endswith('\n')
m0 = len(s.encode())
assert m0 == 138862, m0
L = s.split('\n')
assert len(L) == 612
assert sum(1 for x in L if x.startswith('<tr><td>')) == 241
assert s.count('<tr><td>') == 365
assert s.count('<table') == 4 and s.count('</table>') == 4
i = 530
assert L[i].startswith('<tr><td>353</td>')
assert len(L[i].encode()) == 1025
assert L[i + 1] == '    </table>'
assert s.count('第 353 行是 Round 354 补的') == 1
L.insert(i + 1, ROW)
ue = [k for k, x in enumerate(L) if x.startswith('    <p style="margin-top:14px">表已排到第')]
assert len(ue) == 2, ue
a, b = ue
assert L[a].startswith('    <p style="margin-top:14px">表已排到第 353 行，')
assert L[b].startswith('    <p style="margin-top:14px">表已排到第 352 行，')
L[a] = L[a].replace('表已排到第 353 行，', '表已排到第 354 行，', 1).replace('第 353 行是 Round 354 补的，落点', '第 353 行是 Round 354 补的，第 354 行是 Round 355 补的，落点', 1)
L[b] = L[b].replace('表已排到第 352 行，', '表已排到第 353 行，', 1).replace('第 352 行是 Round 353 补的，落点', '第 352 行是 Round 353 补的，第 353 行是 Round 354 补的，落点', 1)
mt = '\n'.join(L)
m1 = len(mt.encode())
print('map', m0, '->', m1, 'row', len(ROW.encode()))
assert mt.count('表已排到第 354 行，') == 1
assert mt.count('表已排到第 353 行，') == 1
assert mt.count('第 354 行是 Round 355 补的') == 1
assert mt.count('第 353 行是 Round 354 补的') == 2
assert sum(1 for x in L if x.startswith('<tr><td>')) == 242
assert mt.count('<tr><td>') == 366
assert len(L) == 613

n = NOW.read_text()
assert n.endswith('\n')
n0 = len(n.encode())
assert n0 == 22082, n0
N = n.split('\n')
assert len(N) == 227
assert [k for k, x in enumerate(N) if x.strip() == '<ul class="now">'] == [91, 105, 186]
assert len(N[95].encode()) == 397
assert n.count(OLD_LEDGER) == 1
assert n.count('round-354.md') == 0
N[95] = N[95].replace(OLD_LEDGER, NEW_LEDGER, 1)
k = 105
assert N[k + 1].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-353.md">')
N.insert(k + 1, CARD)
DROP = 'https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-350.md'
N = [x for x in N if DROP not in x]
seq = []
for x in N[k + 1: k + 5]:
    assert x.startswith('<li><a class="round"'), x[:60]
    seq.append(x.split('rounds/')[1][:9])
assert seq == ['round-354', 'round-353', 'round-352', 'round-351'], seq
assert N[k + 5].strip() == '</ul>'
nt = '\n'.join(N)
n1 = len(nt.encode())
print('now', n0, '->', n1, 'card', len(CARD.encode()), 'ledger', len(NEW_LEDGER.encode()) - len(OLD_LEDGER.encode()))
assert len(N) == 227
assert nt.count(OLD_LEDGER) == 0
assert nt.count('二百零五条') == 1
assert nt.count('十六万三千九百八十一字节') == 1
assert nt.count('round-354.md') == 2
assert nt.count('round-350.md') == 0

q = IDX.read_text()
assert q.endswith('\n')
q0 = len(q.encode())
assert q0 == 62016, q0
Q = q.split('\n')
assert len(Q) == 328
assert Q[126].startswith('    <b>Latest:</b> ')
assert Q[126].endswith('归零断言真值就是零。')
assert q.count('round-354') == 0
Q[126] = Q[126] + TAIL_SEG
assert Q[128] == '    分轮记录见第 352 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-353.md">round-353</a>。'
Q[128] = '    分轮记录见第 353 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-354.md">round-354</a>。'
qt = '\n'.join(Q)
q1 = len(qt.encode())
print('index', q0, '->', q1, 'seg', len(TAIL_SEG.encode()))
assert len(Q) == 328
assert qt.count('round-353') == 0
assert qt.count('round-354') == 2
assert qt.count('460,894') == 1

print('delta', m1 - m0, n1 - n0, q1 - q0, (m1 - m0) + (n1 - n0) + (q1 - q0))
print('total', 460894 + (m1 - m0) + (n1 - n0) + (q1 - q0))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(mt)
NOW.write_text(nt)
IDX.write_text(qt)
