import hashlib, pathlib

def sz(p): return len(pathlib.Path(p).read_bytes())
def s1(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()

EXPECT = {
    'projects.html': (20373, 'fe1828f932e829fc126abe74a8a60d6158ac3f50'),
    'writing.html': (29554, 'd73f32afc1f266f652e3ed7e674bca1366969cc6'),
}

OPS = {
    'projects.html': [('Last updated December 2026', 'Last updated January 2027')],
    'writing.html': [('Last updated December 2026', 'Last updated January 2027')],
}

for p, (n, h) in EXPECT.items():
    assert sz(p) == n, (p, 'size', sz(p))
    assert s1(p) == h, (p, 'sha1', s1(p))

for p, ops in OPS.items():
    s = pathlib.Path(p).read_text(encoding='utf-8')
    for old, new in ops:
        assert s.count(old) == 1, (p, 'count', s.count(old))
        s = s.replace(old, new)
    pathlib.Path(p).write_text(s, encoding='utf-8')
    print(p, EXPECT[p][0], '->', len(s.encode()))
