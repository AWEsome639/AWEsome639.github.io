import hashlib, sys
from pathlib import Path
NL = chr(10)
ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
IDX = ROOT / 'index.html'
def chk(p, size, sha12):
    b = p.read_bytes()
    if len(b) != size or hashlib.sha1(b).hexdigest()[:12] != sha12:
        print('IN mismatch', p, len(b)); sys.exit(1)
    return b.decode()
chk(MAP, 199672, '79887ad137a4')
chk(NOW, 21835, 'd073cef09255')
chk(IDX, 94228, '847ae51610b4')
M = MAP.read_text().split(NL)
N = NOW.read_text().split(NL)
X = IDX.read_text().split(NL)
assert len(M) == 700 and len(N) == 227 and len(X) == 328
assert M[619].startswith('<tr><td>442</td><td><code>docs/ci/r446-ledgers-a.py</code>')
assert M[620] == '    </table>'
assert M[621].count('表已排到第 442 行') == 1
M[621] = M[621].replace('表已排到第 442 行', '表已排到第 444 行')
OLDTAIL = '第 442 行是 Round 446 补的，落点与一句话'
NEWTAIL = '第 442 行是 Round 446 补的，第 443 行是 Round 447 补的，第 444 行是 Round 448 补的，落点与一句话'
assert M[621].count(OLDTAIL) == 1
M[621] = M[621].replace(OLDTAIL, NEWTAIL)
assert N[106].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-446.md">')
assert N[109].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-443.md">')
for a, b in [('round-446.md', 'round-448.md'), ('共四百一十一份', '共四百一十三份'), ('二百九十一条', '二百九十三条'), ('二十四万七千六百三十九字节', '二十四万九千二百九十字节'), ('已排到第 443 行', '已排到第 445 行')]:
    assert N[95].count(a) == 1, a
    N[95] = N[95].replace(a, b)
assert X[126].count('十六页合计仍 551,468。') == 1
assert X[128].count('446') == 3
R443 = '<tr><td>443</td><td><code>ci/r447-site.py</code>、<code>docs/ci/r447-index.py</code>、<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/rounds/round-447.md</code>、<code>map.html</code>、<code>now.html</code>、<code>index.html</code></td><td>将索引与站点两笔同做、末者建档：索引两页到 247,639 与 219,617、份数句到四百零八份，站点三页到 199,672 / 21,835 / 94,228（<code>e733231</code>），<code>map.html</code> 补第 441、442 行、<code>now.html</code> 四卡换 446–443；十六页合计 551,468 → 553,669；建档 7,973（<code>7c19d52</code> 经 <code>74c4117</code> 订正）</td></tr>'
R444 = '<tr><td>444</td><td><code>docs/ci/r448-ledgers-a.py</code>、<code>docs/ci/r448-ledgers-b.py</code>、<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-448.md</code></td><td>将五份描述型台账对齐到 R447 截面：核对单到 208,159（新起 <code>### Round 447</code> 章）、短链总账到 95,644、阅读地图到 137,065、导航审计到 98,508、对账页到 9,300，五份合计 543,586 → 548,676（<code>769a357</code>、<code>57ebd59</code>）；建档 7,856（<code>af9281a</code>）</td></tr>'
NW448 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-448.md"><b>Round 448</b>\u3000将五份描述型台账推到 R447 截面：核对单到 208,159（新起 <code>### Round 447</code> 章）、短链总账到 95,644、阅读地图到 137,065、导航审计到 98,508、对账页到 9,300，五份合计 543,586 → 548,676（<code>769a357</code>、<code>57ebd59</code>）；建档 7,856（<code>af9281a</code>）。</a></li>'
NW447 = '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-447.md"><b>Round 447</b>\u3000将索引与站点两笔同做、末者建档：索引两页到 247,639 与 219,617（<code>73b0f5b</code>）、站点三页到 199,672 / 21,835 / 94,228（<code>e733231</code>），<code>map.html</code> 补第 441、442 行、<code>now.html</code> 四卡换 446–443；十六页合计 551,468 → 553,669；建档 7,973（<code>7c19d52</code> 经 <code>74c4117</code> 订正）。</a></li>'
P447 = 'Round 447 将索引与站点两笔同做、末者建档：索引两页到 247,639 与 219,617（<code>73b0f5b</code>）、站点三页到 199,672 / 21,835 / 94,228（<code>e733231</code>），<code>map.html</code> 补第 441、442 行、<code>now.html</code> 四卡换 446–443；十六页合计 551,468 → 553,669；建档 7,973（<code>7c19d52</code> 经 <code>74c4117</code> 订正）。'
P448 = 'Round 448 将五份描述型台账推到 R447 截面：核对单到 208,159（新起 <code>### Round 447</code> 章）、短链总账到 95,644、阅读地图到 137,065、导航审计到 98,508、对账页到 9,300（<code>769a357</code>、<code>57ebd59</code>）；建档 7,856（<code>af9281a</code>）；十六页合计仍 553,669。'
M = M[:620] + [R443, R444] + M[620:]
N = N[:106] + [NW448, NW447] + N[106:]
assert N[110].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-444.md">') and N[111].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-443.md">')
N = N[:110] + N[112:]
X[126] = X[126].replace('十六页合计仍 551,468。', '十六页合计仍 551,468。 ' + P447 + ' ' + P448)
X[128] = X[128].replace('446', '448')
nm = NL.join(M)
nn = NL.join(N)
nx = NL.join(X)
assert len(M) == 702 and len(N) == 227 and len(X) == 328
assert len(nm.encode()) == 201107 and len(nn.encode()) == 21832 and len(nx.encode()) == 94959
MAP.write_text(nm)
NOW.write_text(nn)
IDX.write_text(nx)
print('OK', len(nm.encode()), len(nn.encode()), len(nx.encode()))
