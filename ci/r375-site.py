import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ROW369 = ('<tr><td>369</td><td><code>docs/ci/r373-index.py</code>、<code>docs/ci/r373-site.py</code>、'
          '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>map.html</code>、'
          '<code>now.html</code>、<code>index.html</code>、<code>docs/rounds/round-373.md</code></td><td>'
          '补上 R371、R372 欠下的索引与站点两笔：索引两页到 180,527 与 180,930、份数句到三百三十四份；'
          '站点三页到 152,329 / 21,473 / 69,387；两笔数据落库（<code>3139bdd</code> / <code>4871260</code>）；'
          '建档 3,228（<code>b4be49e</code>）</td></tr>')

ROW370 = ('<tr><td>370</td><td><code>docs/ci/r374-ledger-a.py</code>、<code>docs/ci/r374-ledger-b.py</code>、'
          '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
          '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
          '<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-374.md</code></td><td>'
          '只将五份描述型台账从 R371 截面一步推到 R373：核对单到 118,841、短链总账到 72,279、'
          '阅读地图到 114,821、导航审计到 68,167、对账页到 6,526；五文件一笔落库（<code>cfe42a7</code>）；'
          '建档 3,381（<code>821f699</code>）</td></tr>')

CHAIN_OLD = ('第 366 行是 Round 370 补的，第 367 行是 Round 371 补的，'
             '第 368 行是 Round 372 补的，')
CHAIN_NEW = (CHAIN_OLD + '第 369 行是 Round 373 补的，第 370 行是 Round 374 补的，')

CARD374 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-374.md">'
           '<b>Round 374</b>\u3000只将五份描述型台账从 R371 截面一步推到 R373：核对单到 118,841、'
           '短链总账到 72,279、阅读地图到 114,821、导航审计到 68,167、对账页到 6,526，'
           '五文件一笔落库（<code>cfe42a7</code>）；建档 3,381（<code>821f699</code>）。</a></li>')

CARD373 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-373.md">'
           '<b>Round 373</b>\u3000补上 R371、R372 欠下的索引与站点两笔：索引两页到 180,527 与 180,930、'
           '份数句到三百三十四份，站点三页到 152,329 / 21,473 / 69,387，<code>map.html</code> 补第 367、368 行、'
           '<code>now.html</code> 四卡换 372–369；建档 3,228（<code>b4be49e</code>）。</a></li>')

LEDGER_OLD = ('<code>docs/rounds</code> 里一轮一份单轮记录，现写到 <code>round-372.md</code>（R36 起共三百三十七份），'
              '另有一份主索引和一份 153 起的补记（二百一十七条、十八万零五百二十七字节，已排到第 369 行）')
LEDGER_NEW = ('<code>docs/rounds</code> 里一轮一份单轮记录，现写到 <code>round-374.md</code>（R36 起共三百三十九份），'
              '另有一份主索引和一份 153 起的补记（二百一十九条、十八万二千二百二十六字节，已排到第 371 行）')

LATEST_ADD = (' Round 373 补上 R371、R372 欠下的索引与站点两笔：索引两页到 180,527 与 180,930'
              '（<code>3139bdd</code>）、站点三页到 152,329 / 21,473 / 69,387（<code>4871260</code>），'
              '<code>map.html</code> 补第 367、368 行、<code>now.html</code> 四卡换 372–369；十六页合计 481,123；'
              '建档 3,228（<code>b4be49e</code>）。 Round 374 将五份描述型台账从 R371 截面一步推到 R373：'
              '核对单到 118,841、短链总账到 72,279、阅读地图到 114,821、导航审计到 68,167、对账页到 6,526'
              '（<code>cfe42a7</code>）；建档 3,381（<code>821f699</code>）。')

OLD_TAIL = ('    分轮记录见第 372 轮 '
            '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-372.md">round-372</a>。')
NEW_TAIL = ('    分轮记录见第 374 轮 '
            '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-374.md">round-374</a>。')


def do_map():
    p = ROOT / "map.html"
    s = p.read_text(encoding="utf-8")
    assert "<tr><td>369</td>" not in s, "row 369 already present"
    M = s.split("\n")
    j = next(i for i, l in enumerate(M) if l.startswith("<tr><td>368</td>"))
    k = next(i for i in range(j + 1, len(M)) if M[i].strip() == "</table>")
    assert M[k - 1].startswith("<tr><td>368</td>"), "row 368 not last: %r" % (M[k - 1][:30],)
    M[k:k] = [ROW369, ROW370]
    i1 = next(i for i, l in enumerate(M) if "表已排到第 368 行" in l)
    assert M[i1].count("表已排到第 368 行") == 1
    assert M[i1].count(CHAIN_OLD) == 1
    M[i1] = M[i1].replace("表已排到第 368 行", "表已排到第 370 行")
    M[i1] = M[i1].replace(CHAIN_OLD, CHAIN_NEW)
    i2 = next(i for i, l in enumerate(M) if "表已排到第 367 行" in l)
    assert M[i2].count("表已排到第 367 行") == 1
    assert M[i2].count(CHAIN_OLD) == 1
    M[i2] = M[i2].replace("表已排到第 367 行", "表已排到第 369 行")
    M[i2] = M[i2].replace(CHAIN_OLD, CHAIN_NEW)
    out = "\n".join(M)
    assert out.count("<tr><td>") == 382
    assert sum(1 for l in out.split("\n") if l.startswith("<tr><td>")) == 258
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


def do_now():
    p = ROOT / "now.html"
    s = p.read_text(encoding="utf-8")
    assert s.count(LEDGER_OLD) == 1, "ledger sentence hits %d" % s.count(LEDGER_OLD)
    s = s.replace(LEDGER_OLD, LEDGER_NEW)
    N = s.split("\n")
    k = next(i for i, l in enumerate(N) if l.startswith('<li><a class="round" href=')
              and l.count("round-372.md") == 1)
    assert N[k + 1].count("round-371.md") == 1
    assert N[k + 2].count("round-370.md") == 1
    assert N[k + 3].count("round-369.md") == 1
    assert N[k + 4] == "    </ul>", "list end expected, got %r" % (N[k + 4][:30],)
    N[k:k + 4] = [CARD374, CARD373, N[k], N[k + 1]]
    out = "\n".join(N)
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


def do_index():
    p = ROOT / "index.html"
    s = p.read_text(encoding="utf-8")
    assert s.count(OLD_TAIL) == 1, "tail line hits %d" % s.count(OLD_TAIL)
    I = s.split("\n")
    k = next(i for i, l in enumerate(I) if l.startswith("    <b>Latest:</b>"))
    assert I[k].rstrip().endswith("建档 3,057（<code>ad80f95</code>）。")
    I[k] = I[k].rstrip() + LATEST_ADD
    out = "\n".join(I).replace(OLD_TAIL, NEW_TAIL)
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


if __name__ == "__main__":
    print("map.html ->", do_map())
    print("now.html ->", do_now())
    print("index.html ->", do_index())
    if os.environ.get("DRY"):
        sys.exit(0)
