import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ROW367 = ('<tr><td>367</td><td><code>docs/ci/r371-index.py</code>、<code>docs/ci/r371-site.py</code>、'
          '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>map.html</code>、'
          '<code>now.html</code>、<code>index.html</code>、<code>docs/rounds/round-371.md</code></td><td>'
          '补上 R369、R370 欠下的索引与站点两笔：索引两页到 178,849 与 180,003、份数句到三百三十二份；'
          '站点三页到 151,000 / 21,525 / 68,789；两笔数据落库（<code>388271d</code> / <code>d2ca104</code>）；'
          '建档 3,218（<code>d3da73a</code>）</td></tr>')

ROW368 = ('<tr><td>368</td><td><code>docs/ci/r372-ledger-a.py</code>、<code>docs/ci/r372-ledger-b.py</code>、'
          '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
          '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
          '<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-372.md</code></td><td>'
          '只将五份描述型台账从 R369 截面推到 R371：核对单到 117,586、短链总账到 71,631、'
          '阅读地图到 114,080、导航审计到 67,624、对账页到 6,453；五文件一笔落库（<code>73f5be9</code>）；'
          '建档 3,057（<code>ad80f95</code>）</td></tr>')

CHAIN_ADD = ('第 366 行是 Round 370 补的，第 367 行是 Round 371 补的，'
             '第 368 行是 Round 372 补的，')

CARD372 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-372.md">'
           '<b>Round 372</b>\u3000只将五份描述型台账从 R369 截面推到 R371：核对单到 117,586、短链总账到 71,631、'
           '阅读地图到 114,080、导航审计到 67,624、对账页到 6,453，五文件一笔落库（<code>73f5be9</code>）；'
           '建档 3,057（<code>ad80f95</code>）。</a></li>')

CARD371 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-371.md">'
           '<b>Round 371</b>\u3000补上 R369、R370 欠下的索引与站点两笔：索引两页到 178,849 与 180,003、'
           '份数句到三百三十二份，站点三页到 151,000 / 21,525 / 68,789，<code>map.html</code> 补第 366 行、'
           '<code>now.html</code> 四卡换 370–367；建档 3,218（<code>d3da73a</code>）。</a></li>')

LEDGER_OLD = ('<code>docs/rounds</code> 里一轮一份单轮记录，现写到 <code>round-369.md</code>（R36 起共三百三十四份），'
              '另有一份主索引和一份 153 起的补记（二百一十五条、十七万八千八百四十九字节，已排到第 367 行）')
LEDGER_NEW = ('<code>docs/rounds</code> 里一轮一份单轮记录，现写到 <code>round-372.md</code>（R36 起共三百三十七份），'
              '另有一份主索引和一份 153 起的补记（二百一十七条、十八万零五百二十七字节，已排到第 369 行）')

LATEST_ADD = (' Round 371 补上 R369、R370 欠下的索引与站点两笔：索引两页到 178,849 与 180,003'
              '（<code>388271d</code>）、站点三页到 151,000 / 21,525 / 68,789（<code>d2ca104</code>），'
              '<code>map.html</code> 补第 366 行、<code>now.html</code> 四卡换 370–367；十六页合计 479,248；'
              '建档 3,218（<code>d3da73a</code>）。 Round 372 将五份描述型台账从 R369 截面推到 R371：'
              '核对单到 117,586、短链总账到 71,631、阅读地图到 114,080、导航审计到 67,624、对账页到 6,453'
              '（<code>73f5be9</code>）；建档 3,057（<code>ad80f95</code>）。')

OLD_TAIL = ('    分轮记录见第 370 轮 '
            '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-370.md">round-370</a>。')
NEW_TAIL = ('    分轮记录见第 372 轮 '
            '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-372.md">round-372</a>。')


def do_map():
    p = ROOT / "map.html"
    s = p.read_text(encoding="utf-8")
    assert "<tr><td>368</td>" not in s, "row 368 already present"
    M = s.split("\n")
    j = next(i for i, l in enumerate(M) if l.startswith("<tr><td>366</td>"))
    k = next(i for i in range(j + 1, len(M)) if M[i].strip() == "</table>")
    assert M[k - 1].startswith("<tr><td>366</td>"), "row 366 not last: %r" % (M[k - 1][:30],)
    M[k:k] = [ROW367, ROW368]
    # 两段表后句
    i1 = next(i for i, l in enumerate(M) if "表已排到第 366 行" in l)
    assert M[i1].count("表已排到第 366 行") == 1
    assert M[i1].count("第 366 行是 Round 370 补的，") == 1
    M[i1] = M[i1].replace("表已排到第 366 行", "表已排到第 368 行")
    M[i1] = M[i1].replace("第 366 行是 Round 370 补的，", CHAIN_ADD)
    i2 = next(i for i, l in enumerate(M) if "表已排到第 365 行" in l)
    assert M[i2].count("表已排到第 365 行") == 1
    assert M[i2].count("第 366 行是 Round 370 补的，") == 1
    M[i2] = M[i2].replace("表已排到第 365 行", "表已排到第 367 行")
    M[i2] = M[i2].replace("第 366 行是 Round 370 补的，", CHAIN_ADD)
    out = "\n".join(M)
    assert out.count("<tr><td>") == 380
    assert sum(1 for l in out.split("\n") if l.startswith("<tr><td>")) == 256
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


def do_now():
    p = ROOT / "now.html"
    s = p.read_text(encoding="utf-8")
    assert s.count(LEDGER_OLD) == 1, "ledger sentence hits %d" % s.count(LEDGER_OLD)
    s = s.replace(LEDGER_OLD, LEDGER_NEW)
    N = s.split("\n")
    k = next(i for i, l in enumerate(N) if l.startswith('<li><a class="round" href=')
              and l.count("round-370.md") == 1)
    assert N[k + 1].count("round-369.md") == 1
    assert N[k + 2].count("round-368.md") == 1
    assert N[k + 3].count("round-367.md") == 1
    assert N[k + 4] == "    </ul>", "list end expected, got %r" % (N[k + 4][:30],)
    N[k:k + 4] = [CARD372, CARD371, N[k], N[k + 1]]
    out = "\n".join(N)
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


def do_index():
    p = ROOT / "index.html"
    s = p.read_text(encoding="utf-8")
    assert s.count(OLD_TAIL) == 1, "tail line hits %d" % s.count(OLD_TAIL)
    I = s.split("\n")
    k = next(i for i, l in enumerate(I) if l.startswith("    <b>Latest:</b>"))
    assert I[k].rstrip().endswith("建档 3,145（<code>df88d43</code>）。")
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
