import hashlib, pathlib

def sz(p): return len(pathlib.Path(p).read_bytes())
def s1(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()

EXPECT = {
    'index.html': (26456, '6b42cb9b29d44c62b70f2db0663307a1af64ccae'),
}

ADD = ' R293 索引两页接上第 292 行、到 81,585 与 101,670（`9670a21`），补记页表后第五条落齐；载荷换成纯 `.py` 脚本、runner 只留取文件与 `exec` 两行，两层分工写进 `docs/ci/README.md`（`c49b57b`）；站点三页到 77,217 / 21,799 / 26,456（`65d81b5` / `a314f29`），四份描述型台账收口到 363,130（`5c4db19` / `1d2f485`），建档 4,575（`99d4f242`）、另补一刀等宽订正将自述字节写准（`6221d09`）；`map.html` 第六节轮次表补第 292 行。'

OPS = [
    ('已到 257 份（R36–R292）', '已到 258 份（R36–R293）'),
    ('；`map.html` 第六节轮次表补第 291 行。', '；`map.html` 第六节轮次表补第 291 行。' + ADD),
    ('分轮记录见第 292 轮', '分轮记录见第 293 轮'),
    ('Last updated December 2026', 'Last updated January 2027'),
    ('href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-292.md">round-292</a>',
     'href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-293.md">round-293</a>'),
]

for p, (n, h) in EXPECT.items():
    assert sz(p) == n, (p, 'size', sz(p))
    assert s1(p) == h, (p, 'sha1', s1(p))

s = pathlib.Path('index.html').read_text(encoding='utf-8')
for old, new in OPS:
    assert s.count(old) == 1, ('op', old[:30], s.count(old))
    s = s.replace(old, new)
pathlib.Path('index.html').write_text(s, encoding='utf-8')
print('index.html', EXPECT['index.html'][0], '->', len(s.encode()))
