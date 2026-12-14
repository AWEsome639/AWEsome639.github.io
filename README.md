# AWEsome639.github.io

Personal site of **Zile WANG · 王子乐**, served with GitHub Pages at
<https://awesome639.github.io/>.

## Pages

- `index.html` — home page: featured projects, headline numbers, writing
  links, and profiles elsewhere (GitHub, LinkedIn, Kaggle, Zindi, ORCID).
- `writing.html` — index of engineering notes, grouped in series
  (foundations, recomputable gates, delivery overview, governance files,
  README walkthroughs, competition code, evidence boundaries, writeup
  figures). The notes themselves live as GitHub issues in the
  `one-more`, `data-science-competitions`, and `shihai-nfl-figs`
  repositories; this page is the index over them.
- `favicon.svg` — site icon.

Both pages are hand-written static HTML with inline CSS; there is no
build step or framework.

## Regenerating the writing index

`writing.html` is derived data, not a hand-maintained list. After adding
or closing a note, rebuild it from live GitHub issue titles:

```sh
python3 tools/build_writing_index.py           # regenerate writing.html
python3 tools/build_writing_index.py --check   # exit 1 if page/labels drift
```

The script is standard-library only and requires the `gh` CLI to be
authenticated (read-only access to public issues). CI runs the same
check via `.github/workflows/check-writing-index.yml`, so commit the
regenerated `writing.html` together with any note changes.

## License

MIT — see [LICENSE](LICENSE).
