# r310 site: map row 309 + now cards 306-309 + index Latest R309 paragraph
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'

ROW309 = '<tr><td>309</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/round-309.md</code>、<code>docs/ci/</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>索引两页接上第 308 行、补记页到 102,720、主索引 115,673、份数句到二百七十三份；站点三页一笔到 91,843 / 21,823 / 34,604，Now 四卡换 305–308、台账句到一百五十九条、十万二千七百二十字节，now 长了 16 字节；四份描述型台账分两支收口到十六页合计 386,204；建档 2,711；这一轮干跑里逮住一处计数时机坑：先删后数，数的是另一件事，断言得说清站在删前还是删后</td></tr>'

CARD309 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-309.md"><b>Round 309</b>\u3000索引两页接上第 308 行、份数句到二百七十三份（<code>934a793</code>）；站点三页一笔到 91,843 / 21,823 / 34,604（<code>cc60375</code>）；四份描述型台账分两支收口到 386,204（<code>c737c6d</code> / <code>f40d82e</code>）；建档 2,711（<code>3745ff5</code>）；另记一法：先删后数，断言的数得说清站在哪一侧。</li>'
assert '\u3000' in CARD309 and CARD309.count('\u3000') == 1

PARA = ' R309 站点一笔（`cc60375`）：map 接上第 308 行、到 91,843，now 四卡换 305–308、到 21,823，首页 `Latest` 补 R308 一段、到 34,604，十六页合计 386,204；主页索引两页接上第 308 行、到 102,720 与 115,673（`934a793`），四份描述型台账分两支收口（`c737c6d` / `f40d82e`），建档 2,711（`3745ff5`）；第六节轮次表补第 308 行。另记：先删后数，数的是另一件事——断言得说清站在删前还是删后。'

# ---- map.html ----
m = MAP.read_text(encoding='utf-8')
ML = m.split('\n')
hits = [i for i, l in enumerate(ML) if l.startswith('<tr><td>308</td>')]
assert len(hits) == 1, ('map row anchor', len(hits))
r = hits[0]
assert ML[r + 1].startswith('    </table>'), repr(ML[r + 1][:20])
assert ROW309 not in m
ML.insert(r + 1, ROW309)
assert sum(1 for l in ML if l.startswith('<tr><td>309</td>')) == 1
p = [i for i, l in enumerate(ML) if l.startswith('    <p style="margin-top:14px">表已排到第 308 行')]
assert len(p) == 1, ('map p anchor', len(p))
assert ML[p[0]].count('表已排到第 308 行') == 1
assert ML[p[0]].count('第 308 行是 Round 309 补的，落点') == 1
ML[p[0]] = ML[p[0]].replace('表已排到第 308 行，从 01', '表已排到第 309 行，从 01')
ML[p[0]] = ML[p[0]].replace('第 308 行是 Round 309 补的，落点', '第 308 行是 Round 309 补的，第 309 行是 Round 310 补的，落点')
assert ML[p[0]].count('表已排到第 309 行') == 1
assert ML[p[0]].count('第 309 行是 Round 310 补的') == 1
m2 = '\n'.join(ML)

# ---- now.html ----
n = NOW.read_text(encoding='utf-8')
NL = n.split('\n')
jl = [i for i, l in enumerate(NL) if l.startswith('      <li><b>台账</b><span>')]
assert len(jl) == 1, ('now ledger line', len(jl))
j = jl[0]
assert NL[j].count('round-308.md') == 1
assert NL[j].count('共二百七十三份') == 1
assert NL[j].count('一百五十九条、十万二千七百二十字节，已排到第 308 行') == 1
NL[j] = NL[j].replace('round-308.md', 'round-309.md').replace('共二百七十三份', '共二百七十四份').replace(
    '一百五十九条、十万二千七百二十字节，已排到第 308 行', '一百六十条、十万四千零五十二字节，已排到第 309 行')
assert NL[j].count('round-309.md') == 1 and NL[j].count('共二百七十四份') == 1
assert NL[j].count('一百六十条、十万四千零五十二字节，已排到第 309 行') == 1
keep = [l for l in NL if 'round-305.md' not in l]
assert len(keep) == len(NL) - 1, (len(NL), len(keep))
cards = [i for i, l in enumerate(keep) if l.startswith('<li><a class="round" href')]
assert len(cards) == 3, ('cards after removal', len(cards))
assert keep[cards[0]].count('round-308.md') == 1
assert CARD309 not in n
keep.insert(cards[0], CARD309)
cards2 = [i for i, l in enumerate(keep) if l.startswith('<li><a class="round" href')]
assert len(cards2) == 4
assert keep[cards2[0]].count('round-309.md') == 1
assert keep[cards2[3]].count('round-306.md') == 1
n2 = '\n'.join(keep)

# ---- index.html ----
t = IDX.read_text(encoding='utf-8')
TL = t.split('\n')
lb = [i for i, l in enumerate(TL) if l.startswith('    <b>Latest:</b> ')]
assert len(lb) == 1, ('index latest line', len(lb))
i = lb[0]
assert TL[i].count('另记：同一行里两处同名，先将两段合成一整串一次换') == 1
assert PARA not in t
TL[i] = TL[i] + PARA
rd = [i for i, l in enumerate(TL) if l.startswith('    分轮记录见第 308 轮 ')]
assert len(rd) == 1, ('index record line', len(rd))
k = rd[0]
assert TL[k].count('round-308') == 2, TL[k].count('round-308')
TL[k] = TL[k].replace('第 308 轮', '第 309 轮').replace('round-308', 'round-309')
assert TL[k].count('round-309') == 2 and TL[k].count('第 309 轮') == 1
assert TL[k].count('round-308') == 0
t2 = '\n'.join(TL)

print('map', len(m.encode()), '->', len(m2.encode()))
print('now', len(n.encode()), '->', len(n2.encode()))
print('index', len(t.encode()), '->', len(t2.encode()))
if os.environ.get('DRY'):
    sys.exit(0)
MAP.write_text(m2, encoding='utf-8')
NOW.write_text(n2, encoding='utf-8')
IDX.write_text(t2, encoding='utf-8')
