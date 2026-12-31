import hashlib, pathlib

def size(p): return len(pathlib.Path(p).read_bytes())
def sha1(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()

EXPECT = {
    'index.html': (26084, '74fb887e958c59e06134f4a6c9f6ee8386490eb8'),
}

OPS = {
    'index.html': [
        ('`map.html` 第六节轮次表补第 290 行。', '`map.html` 第六节轮次表补第 290 行。 R292 索引两页接上第 291 行、到 80,091 与 101,098（`35e552b`），补记页表后新添「号与字节的取法」一节；站点三页分两笔到 76,659 / 21,767 / 26,084（`e10077f` / `c9b113d`），四份描述型台账与核对单收口到 362,168（`5ddd38c` 与 `741a6a0`），建档 4,741（`28b51c6`）；`map.html` 第六节轮次表补第 291 行。'),
        ('已到 256 份（R36–R291）', '已到 257 份（R36–R292）'),
        ('    分轮记录见第 291 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-291.md">round-291</a>。', '    分轮记录见第 292 轮 <a href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-292.md">round-292</a>。'),
    ],
}

for p, (sz, h) in EXPECT.items():
    assert size(p) == sz, (p, 'size', size(p), sz)
    assert sha1(p) == h, (p, 'sha1', sha1(p))

for p, ops in OPS.items():
    s = pathlib.Path(p).read_text(encoding='utf-8')
    for old, new in ops:
        c = s.count(old)
        assert c == 1, (p, 'count', c, old[:60])
        s = s.replace(old, new)
    pathlib.Path(p).write_text(s, encoding='utf-8')
    print(p, EXPECT[p][0], '->', len(s.encode()))
