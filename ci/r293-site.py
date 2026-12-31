import hashlib, pathlib

def size(p): return len(pathlib.Path(p).read_bytes())
def sha1(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()

EXPECT = {
    'map.html': (76659, '7c15af2eaa3a98754e2e47f4577ce5dd64216c0c'),
    'now.html': (21767, '68b363829ac0894a719f51502d85a987c3eea761'),
}

OPS = {
    'map.html': [
        ('核对单补分推与手写子串 op 两处</td></tr>\n    </table>', '核对单补分推与手写子串 op 两处</td></tr>\n<tr><td>292</td><td><code>docs/rounds/index-tail.md</code>、<code>docs/rounds/README.md</code>、<code>docs/ci/</code>、<code>docs/rounds/round-292.md</code></td><td>索引两页接上第 291 行，表后添「号与字节的取法」一节、主索引份数到二百五十六份，补记页 80,091、主索引 101,098；四份描述型台账分两支收口到 362,168，Now 四卡换 288–291，站点三页分两笔各落一笔，核对单补「绿灯不等于有提交」与「载荷与执行分开」两处</td></tr>\n    </table>'),
        ('表已排到第 291 行', '表已排到第 292 行'),
        ('第 291 行是 Round 292 补的，落点', '第 291 行是 Round 292 补的，第 292 行是 Round 293 补的，落点'),
    ],
    'now.html': [
        ('现写到 <code>round-291.md</code>（R36 起共二百五十六份），另有一份主索引和一份 153 起的补记（一百四十二行、八万零九十一字节，已排到第 291 行）', '现写到 <code>round-292.md</code>（R36 起共二百五十七份），另有一份主索引和一份 153 起的补记（一百四十三行、八万一千五百八十五字节，已排到第 292 行）'),
        ('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-291.md"><b>Round 291</b>', '<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-292.md"><b>Round 292</b>\u3000索引两页接上第 291 行：补记页 80,091、主索引 101,098、份数句到二百五十六份（<code>35e552b</code>）；站点三页分两笔、map 76,659、Now 21,767、首页 26,084（<code>e10077f</code> / <code>c9b113d</code>）；四份台账到 362,168（<code>5ddd38c</code> / <code>741a6a0</code>）；建档 4,741（<code>28b51c6</code>）</a></li>\n<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-291.md"><b>Round 291</b>'),
        ('\n      <li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-288.md"><b>Round 288</b>\u3000索引两页接上第 287 行：补记页 74,381、主索引 99,024、份数句到二百五十二份（<code>9d46240</code>）；站点三页跟进、map 74,423、Now 21,680、首页 24,700（<code>45327ce</code>）；四份台账到 358,461（<code>c8d2ca9</code>）；建档 5,273、另补一刀订正（<code>e85fe15</code>）</a></li>', ''),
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
