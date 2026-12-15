#!/usr/bin/env python3
"""Rebuild writing.html from live GitHub issue titles.

The writing index is derived data, not a hand-maintained list. Run this after
adding or closing a note; --check makes it usable as a CI gate.

    python3 tools/build_writing_index.py            # regenerate ../writing.html
    python3 tools/build_writing_index.py --check    # exit 1 if page, labels, or declared counts drift

Requires the `gh` CLI to be authenticated (read-only access to public issues).
Standard library only.
"""
import argparse
import base64
import html
import json
import os
import re
import subprocess
import sys

REPOS = ["one-more", "data-science-competitions", "shihai-nfl-figs"]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "writing.html")
INDEX_HTML = os.path.join(ROOT, "index.html")
PROFILE_REPO = "AWEsome639/AWEsome639"
PROFILE_README = "README.md"

SERIES = [
    ("01", "Foundations · 长文",
     "Ten longer essays: recomputable gates, a CI false positive, i18n, offline achievements, delivery identity, known gaps and constrained builds.",
     [("one-more", list(range(3, 10))), ("data-science-competitions", [1, 2, 3])]),
    ("02", "Recomputable gates, one by one · 可复算门禁逐条",
     "The check_*.py gates, why each threshold is what it is, what its pass count does not imply, the whitelist self-check now wired into CI, the audit that took the unwired checks from 18 down to the 6 report-only scripts, the pass that gave 5 of those real exit codes (GATES 46 -> 51), and the self-audit that found my own blanket RTL exemption releasing 5 sites in silence.",
     [("one-more", list(range(10, 20)) + [41, 43, 44, 45, 46, 47])]),
    ("03", "Delivery overview, item by item · 交付总览逐项",
     "The 12 measured items, package identity, constrained builds, DryRun, evidence boundaries, and all four known gaps taken apart separately.",
     [("one-more", [20, 21, 22, 23, 24, 26, 27, 28, 29])]),
    ("04", "Governance files, clause by clause · 治理文件逐条",
     "ci.yml, SECURITY.md, CONTRIBUTING.md, issue/PR templates and the note-prefix convention — the reasoning behind each rule.",
     [("one-more", list(range(30, 38)))]),
    ("05", "README, section by section · README 逐节",
     "Invitation testing and version numbers, the 355 / 394 dual figure, and the license boundary.",
     [("one-more", [38, 39, 40])]),
    ("06", "Competition code, directory by directory · 竞赛代码逐目录",
     "Nine directories of real code: knee/, drivendata, ai-studio, name-that-llm, s6e10 and the RSNA 0.958 path.",
     [("data-science-competitions", list(range(4, 13)))]),
    ("07", "Evidence boundaries · 证据边界",
     "What the three-way classification in COMPETITIONS.md is for, and how the 84 / 18 / top-3.7% figures are defined.",
     [("data-science-competitions", [13, 14])]),
    ("08", "Writeup figures, one by one · writeup 配图逐张",
     "fig1–fig9 read against the real NFL WRITEUP.md numbers: -0.33 / +0.30, +0.28 95% CI, ICC 0.045, Bonferroni.",
     [("shihai-nfl-figs", list(range(1, 10)))])]

# GitHub-side series labels must stay in lockstep with the 8 sections above.
SERIES_LABEL = {
    "01": "notes:foundations", "02": "notes:gates", "03": "notes:delivery",
    "04": "notes:governance", "05": "notes:readme", "06": "notes:competitions",
    "07": "notes:evidence", "08": "notes:figures",
}

CSS = '''
  :root{--bg:#0d0f12;--panel:#14181d;--line:#232a33;--fg:#e8edf3;--dim:#8b97a6;
        --accent:#69a7ff;--accent2:#7ee0b8}
  *{box-sizing:border-box}
  html,body{margin:0;padding:0;background:var(--bg);color:var(--fg)}
  body{font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI","Helvetica Neue",
       "PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
       -webkit-font-smoothing:antialiased}
  .wrap{max-width:860px;margin:0 auto;padding:72px 24px 96px}
  header{margin-bottom:48px}
  h1{font-size:34px;line-height:1.2;margin:0 0 10px;letter-spacing:-.02em}
  .sub{color:var(--dim);font-size:16px;margin:0}
  .tag{color:var(--accent);font-size:13px;letter-spacing:.08em;text-transform:uppercase;margin:0 0 18px}
  .links{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
  .links a{color:var(--fg);text-decoration:none;border:1px solid var(--line);
           background:var(--panel);padding:7px 13px;border-radius:8px;font-size:14px;
           transition:border-color .15s ease,transform .15s ease}
  .links a:hover{border-color:var(--accent);transform:translateY(-1px)}
  h2{font-size:15px;letter-spacing:.02em;color:var(--fg);margin:44px 0 14px;font-weight:600}
  .idx{color:var(--accent);font-family:ui-monospace,SFMono-Regular,Menlo,monospace;margin-right:6px}
  .count{color:var(--dim);font-size:12px;font-weight:400;margin-left:8px;
         border:1px solid var(--line);border-radius:20px;padding:2px 9px;vertical-align:2px}
  .card{border:1px solid var(--line);background:var(--panel);border-radius:12px;
        padding:20px 22px}
  .lead{margin:0 0 14px;color:var(--dim);font-size:14.5px}
  ul.notes{list-style:none;margin:0;padding:0}
  ul.notes li{border-top:1px solid var(--line);padding:9px 0;font-size:14.5px}
  ul.notes li:first-child{border-top:0;padding-top:0}
  ul.notes a{color:var(--fg);text-decoration:none}
  ul.notes a:hover{color:var(--accent)}
  .num{display:inline-block;min-width:34px;color:var(--accent);
       font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:13px}
  .toc{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
  .toc a{color:var(--dim);text-decoration:none;border:1px solid var(--line);
         border-radius:8px;padding:5px 11px;font-size:13px}
  .toc a:hover{color:var(--accent);border-color:var(--accent)}
  footer{margin-top:72px;color:var(--dim);font-size:13px;border-top:1px solid var(--line);padding-top:22px}
  .q{color:var(--accent2)}
  @media (max-width:520px){h1{font-size:27px}.wrap{padding:52px 18px 72px}}
'''


def esc(s):
    return html.escape(s, quote=False)


def fetch(repo):
    out = subprocess.check_output(
        ["gh", "api", f"repos/AWEsome639/{repo}/issues", "-X", "GET",
         "-f", "state=all", "-f", "per_page=100"], text=True)
    return {i["number"]: i for i in json.loads(out) if "pull_request" not in i}


def build(by):
    def link(repo, n):
        it = by[repo][n]
        return (f'<li><a href="{esc(it["html_url"])}">'
                f'<span class="num">#{n}</span> {esc(it["title"])}</a></li>')

    def nums(repo, spec):
        d = by[repo]
        return [n for n in spec if n in d and d[n]["state"] == "open"
                and d[n]["title"].startswith("[")]

    parts, total = [], 0
    for idx, name, desc, groups in SERIES:
        items = [link(repo, n) for repo, spec in groups for n in nums(repo, spec)]
        total += len(items)
        parts.append(f'''  <section class="series" id="s{idx}">
    <h2><span class="idx">{idx}</span> {esc(name)} <span class="count">{len(items)} notes</span></h2>
    <div class="card">
      <p class="lead">{esc(desc)}</p>
      <ul class="notes">
{chr(10).join("        " + x for x in items)}
      </ul>
    </div>
  </section>''')

    toc = "".join(f'<a href="#s{idx}">{idx} {esc(name.split(" · ")[0])}</a>'
                  for idx, name, _, _ in SERIES)

    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Engineering notes · Zile WANG · 王子乐</title>
<meta name="description" content="{total} recomputable engineering notes by Zile WANG (王子乐): HarmonyOS / ArkTS gates, delivery audits, competition code and NFL writeup figures.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://awesome639.github.io/writing.html">
<meta property="og:title" content="Engineering notes · Zile WANG · 王子乐">
<meta property="og:description" content="{total} notes, each with a rerunnable command or an evidence path.">
<meta name="twitter:card" content="summary">
<link rel="canonical" href="https://awesome639.github.io/writing.html">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">

  <header>
    <p class="tag">Index · {total} notes</p>
    <h1>Engineering notes</h1>
    <p class="sub">
      Written in Chinese, published as GitHub issues across three repositories.<br>
      Every note answers one question, gives a rerunnable command (or an evidence path),
      and says why it was worth writing down separately.
    </p>
    <nav class="links">
      <a href="index.html">← Home</a>
      <a href="https://github.com/AWEsome639">GitHub</a>
      <a href="https://github.com/AWEsome639/one-more/blob/main/CONTRIBUTING.md">How the numbers are defined</a>
    </nav>
    <div class="toc">{toc}</div>
  </header>

  <div class="card" style="margin-bottom:8px">
    <p class="lead" style="margin:0">
      Series 02–05 live in <b>one-more</b>, 06–07 in <b>data-science-competitions</b>,
      08 in <b>shihai-nfl-figs</b>. These are working notes, not requests for help —
      no action is needed on any of them. One duplicate (#25 in one-more, created by a
      gateway retry) was closed; #21 is the canonical copy, which is why the index
      lists {total} unique notes. This page is generated by
      <code>tools/build_writing_index.py</code> from live issue titles — rerun it after
      adding a note, or use <code>--check</code> to detect drift.
    </p>
  </div>

{chr(10).join(parts)}

  <footer>
    <span class="q">「只写能复算的事实。」</span><br>
    Last updated December 2026 · <a href="index.html" style="color:var(--dim)">awesome639.github.io</a>
  </footer>

</div>
</body>
</html>
'''


def label_drift(by):
    """Return (repo, number, got, want) for notes whose series label is wrong."""
    bad = []
    for idx, name, desc, groups in SERIES:
        want = SERIES_LABEL[idx]
        for repo, spec in groups:
            for n in spec:
                it = by[repo].get(n)
                if not it or it["state"] != "open" or not it["title"].startswith("["):
                    continue
                got = [l["name"] for l in it["labels"] if l["name"].startswith("notes:")]
                if got != [want]:
                    bad.append((repo, n, got, want))
    return bad


def gh_text(repo, path):
    """Read a UTF-8 text file from a public repo through the gh CLI."""
    raw = subprocess.check_output(
        ["gh", "api", f"repos/{repo}/contents/{path}", "-X", "GET",
         "--jq", ".content"], text=True)
    return base64.b64decode(raw).decode("utf-8", errors="replace")


def declared_count_drift(total):
    """Return (source, declared, actual) for pages that hard-code the note count.

    writing.html is checked byte-for-byte above; but index.html and the profile
    README also state "N notes" by hand. When note #41 was added, writing.html
    was regenerated while those two still said 60 -- so the gate now checks them.
    """
    bad = []
    try:
        idx = open(INDEX_HTML, encoding="utf-8").read()
    except OSError:
        idx = ""
    for label, pat in (
        ("index.html: 'N notes across 8 series'", r"(\d+)\s+notes across 8 series"),
        ("index.html: 'Browse all N notes'", r"Browse all (\d+)\s+notes"),
    ):
        m = re.search(pat, idx)
        if not m:
            bad.append((label, "missing", total))
        elif int(m.group(1)) != total:
            bad.append((label, m.group(1), total))
    readme = gh_text(PROFILE_REPO, PROFILE_README)
    m = re.search(r"一共\s*\*\*(\d+)\s*篇\*\*", readme)
    label = f"{PROFILE_REPO}/{PROFILE_README}: '一共 **N 篇**'"
    if not m:
        bad.append((label, "missing", total))
    elif int(m.group(1)) != total:
        bad.append((label, m.group(1), total))
    return bad


def label_size_drift():
    """Return (repo, label, declared, actual) for series labels whose '(N)' is stale.

    Each series label carries its size in the description, e.g.
    'Recomputable gates, one by one (16)'. That is the last hand-written figure in
    the system: adding a note regenerates writing.html and can add the label, but
    nobody is forced to touch the number, so the label ends up advertising a size
    that no longer matches the index. SERIES is the source of truth here.
    """
    want = {}
    for idx, _name, _desc, groups in SERIES:
        lbl = SERIES_LABEL[idx]
        want[lbl] = want.get(lbl, 0) + sum(len(spec) for _r, spec in groups)
    seen = {}
    bad = []
    for repo in REPOS:
        raw = subprocess.check_output(
            ["gh", "api", f"repos/AWEsome639/{repo}/labels", "-X", "GET",
             "-f", "per_page=100", "--jq",
             '[.[] | select(.name | startswith("notes:")) | {name, description}]'],
            text=True)
        for lbl in json.loads(raw):
            name = lbl["name"]
            seen.setdefault(name, [])
            seen[name].append(repo)
            if name not in want:
                bad.append((repo, name, "not in SERIES_LABEL", "known label"))
                continue
            m = re.search(r"\((\d+)\)\s*$", lbl.get("description") or "")
            if not m:
                bad.append((repo, name, "no '(N)' suffix", want[name]))
            elif int(m.group(1)) != want[name]:
                bad.append((repo, name, m.group(1), want[name]))
    for name in want:
        if name not in seen:
            bad.append(("(any repo)", name, "missing", want[name]))
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="do not write; exit 1 if writing.html, series labels, label sizes, "
                         "or declared counts drift")
    args = ap.parse_args()

    by = {r: fetch(r) for r in REPOS}
    doc = build(by)
    current = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else None

    if args.check:
        ok = True
        if current == doc:
            print(f"OK: writing.html is up to date ({doc.count('<li><a href')} notes)")
        else:
            print("STALE: writing.html differs from live issue titles; "
                  "run python3 tools/build_writing_index.py", file=sys.stderr)
            ok = False
        drift = label_drift(by)
        if drift:
            print(f"LABEL DRIFT: {len(drift)} notes have a wrong/missing series label",
                  file=sys.stderr)
            for repo, n, got, want in drift:
                print(f"  {repo}#{n}: got {got}, want [{want}]", file=sys.stderr)
            ok = False
        else:
            print("OK: all series labels match the 8 index sections")
        total = doc.count('<li><a href')
        count_bad = declared_count_drift(total)
        if count_bad:
            print(f"COUNT DRIFT: {len(count_bad)} hand-written note count(s) disagree with {total}",
                  file=sys.stderr)
            for src, got, want in count_bad:
                print(f"  {src}: says {got}, actual {want}", file=sys.stderr)
            ok = False
        else:
            print(f"OK: index.html and profile README both declare the same count ({total})")
        size_bad = label_size_drift()
        if size_bad:
            print(f"LABEL SIZE DRIFT: {len(size_bad)} series label(s) advertise a wrong count",
                  file=sys.stderr)
            for repo, name, got, want in size_bad:
                print(f"  {repo} {name}: says {got}, index has {want}", file=sys.stderr)
            ok = False
        else:
            print("OK: every series label's '(N)' matches its section size")
        return 0 if ok else 1

    if current == doc:
        print(f"unchanged ({doc.count('<li><a href')} notes)")
        return 0
    open(OUT, "w", encoding="utf-8").write(doc)
    print(f"wrote {OUT} ({doc.count('<li><a href')} notes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
