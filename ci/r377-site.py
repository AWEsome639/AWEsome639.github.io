import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ROW371 = ('<tr><td>371</td><td><code>docs/ci/r375-index.py</code>、<code>docs/ci/r375-site.py</code>、'
          '<code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>map.html</code>、'
          '<code>now.html</code>、<code>index.html</code>、<code>docs/rounds/round-375.md</code></td><td>'
          '补上 R373、R374 欠下的索引与站点两笔：索引两页到 182,226 与 181,869、份数句到三百三十六份；'
          '站点三页到 153,664 / 21,530 / 69,997；两笔数据落库（<code>c5d30b0</code> / <code>90b7df6</code>）；'
          '建档 3,373（<code>995cdb7</code>）</td></tr>')

ROW372 = ('<tr><td>372</td><td><code>docs/ci/r376-ledger-a.py</code>、<code>docs/ci/r376-ledger-b.py</code>、'
          '<code>docs/publish-checks.md</code>、<code>docs/shortlink-inventory.md</code>、'
          '<code>docs/reading-map.md</code>、<code>docs/site-nav-audit.md</code>、'
          '<code>docs/rounds/sums-audit.md</code>、<code>docs/rounds/round-376.md</code></td><td>'
          '只将五份描述型台账从 R371 截面一步推到 R375：核对单到 120,108、短链总账到 72,967、'
          '阅读地图到 115,574、导航审计到 68,722、对账页到 6,599；五文件一笔落库（<code>923237e</code>）；'
          '建档 3,312（<code>f993a15</code>）</td></tr>')

CHAIN_OLD = '第 370 行是 Round 374 补的，'
CHAIN_NEW = CHAIN_OLD + '第 371 行是 Round 375 补的，第 372 行是 Round 376 补的，'

CARD376 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-376.md">'
           '<b>Round 376</b>\u3000将五份描述型台账从 R371 截面一步推到 R375：核对单到 120,108、'
           '短链总账到 72,967、阅读地图到 115,574、导航审计到 68,722、对账页到 6,599，'
           '五文件一笔落库（<code>923237e</code>）；建档 3,312（<code>f993a15</code>）。</a></li>')

CARD375 = ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-375.md">'
           '<b>Round 375</b>\u3000补上 R373、R374 欠下的索引与站点两笔：索引两页到 182,226 与 181,869、'
           '份数句到三百三十六份，站点三页到 153,664 / 21,530 / 69,997，<code>map.html</code> 补第 369、370 行、'
           '<code>now.html</code> 四卡换 374–371；建档 3,373（<code>995cdb7</code>）。</a></li>')

LEDGER_OLD = ('<code>docs/rounds</code> 里一轮一份单轮记录，现写到 <code>round-374.md</code>（R36 起共三百三十九份），'
              '另有一份主索引和一份 153 起的补记（二百一十九条、十八万二千二百二十六字节，已排到第 371 行）')
LEDGER_NEW = ('<code>docs/rounds</code> 里一轮一份单轮记录，现写到 <code>round-376.md</code>（R36 起共三百四十份），'
              '另有一份主索引和一份 153 起的补记（二百二十一条、十八万三千九百二十二字节，已排到第 373 行）')

LATEST_ADD = (' Round 375 补上 R373、R374 欠下的索引与站点两笔：索引两页到 182,226 与 181,869'
              '（<code>c5d30b0</code>）、站点三页到 153,664 / 21,530 / 69,997（<code>90b7df6</code>），'
              '<code>map.html</code> 补第 369、370 行、<code>now.html</code> 四卡换 374–371；十六页合计 483,125；'
              '建档 3,373（<code>995cdb7</code>）。 Round 376 将五份描述型台账从 R371 截面一步推到 R375：'
              '核对单到 120,108、短链总账到 72,967、阅读地图到 115,574、导航审计到 68,722、对账页到 6,599'
              '（<code>923237e</code>）；建档 3,312（<code>f993a15</code>）。')

OLD_TAIL = ('    分轮记录见第 374 轮 '
            '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-374.md">round-374</a>。')
NEW_TAIL = ('    分轮记录见第 376 轮 '
            '<a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-376.md">round-376</a>。')


def do_map():
    p = ROOT / "map.html"
    s = p.read_text(encoding="utf-8")
    assert "<tr><td>371</td>" not in s, "row 371 already present"
    M = s.split("\n")
    j = next(i for i, l in enumerate(M) if l.startswith("<tr><td>370</td>"))
    k = next(i for i in range(j + 1, len(M)) if M[i].strip() == "</table>")
    assert M[k - 1].startswith("<tr><td>370</td>"), "row 370 not last: %r" % (M[k - 1][:30],)
    M[k:k] = [ROW371, ROW372]

    # 两段表后句并成一段：先把短的那段（第 369 行）的分句逐条核进长的那段，再整行删掉。
    i1 = next(i for i, l in enumerate(M) if "表已排到第 370 行" in l)
    i2 = next(i for i, l in enumerate(M) if "表已排到第 369 行" in l)
    long_p, short_p = M[i1], M[i2]
    norm = short_p.replace("表已排到第 369 行", "表已排到第 370 行")
    clause_long = set(x.strip() for x in long_p.split("，"))
    clause_short = set(x.strip() for x in norm.split("，"))
    assert clause_short <= clause_long, "短段有长段没有的分句：%r" % (clause_short - clause_long,)

    assert long_p.count("表已排到第 370 行") == 1
    assert long_p.count(CHAIN_OLD) == 1
    new_long = long_p.replace("表已排到第 370 行", "表已排到第 372 行").replace(CHAIN_OLD, CHAIN_NEW)
    M[i1] = new_long
    del M[i2]

    out = "\n".join(M)
    assert out.count("表已排到第") == 1, "两段表后句应只剩一段，现 %d 段" % out.count("表已排到第")
    assert out.count("<tr><td>") == 384
    assert sum(1 for l in out.split("\n") if l.startswith("<tr><td>")) == 260
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


def do_now():
    p = ROOT / "now.html"
    s = p.read_text(encoding="utf-8")
    assert s.count(LEDGER_OLD) == 1, "ledger sentence hits %d" % s.count(LEDGER_OLD)
    s = s.replace(LEDGER_OLD, LEDGER_NEW)
    N = s.split("\n")
    k = next(i for i, l in enumerate(N) if l.startswith('<li><a class="round" href=')
              and l.count("round-374.md") == 1)
    assert N[k + 1].count("round-373.md") == 1
    assert N[k + 2].count("round-372.md") == 1
    assert N[k + 3].count("round-371.md") == 1
    assert N[k + 4] == "    </ul>", "list end expected, got %r" % (N[k + 4][:30],)
    N[k:k + 4] = [CARD376, CARD375, N[k], N[k + 1]]
    out = "\n".join(N)
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


def do_index():
    p = ROOT / "index.html"
    s = p.read_text(encoding="utf-8")
    assert s.count(OLD_TAIL) == 1, "tail line hits %d" % s.count(OLD_TAIL)
    I = s.split("\n")
    k = next(i for i, l in enumerate(I) if l.startswith("    <b>Latest:</b>"))
    assert I[k].rstrip().endswith("建档 3,381（<code>821f699</code>）。")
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
