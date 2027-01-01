import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
U = '\u3000'

MP = ROOT / 'map.html'
m = MP.read_text()
assert len(m.encode()) == 118344, len(m.encode())
ML = m.split('\n')
heads0 = sum(1 for l in ML if l.startswith('<tr><td>'))
subs0 = m.count('<tr><td>')
assert heads0 == 222 and subs0 == 346, (heads0, subs0)
assert len([k for k, l in enumerate(ML) if l.startswith('<tr><td>334</td>')]) == 1
k = [j for j, l in enumerate(ML) if l.startswith('<tr><td>334</td>')][0]
assert ML[k + 1] == '    </table>'
old = ML[k]
R5 = old.replace('334', '\x01').replace('333', '334').replace('\x01', '335')
for a, b in [('138,218', '139,401'), ('144,878', '146,012'), ('二百九十九份', '三百份'), ('117,367', '118,344'), ('22,160', '22,121'), ('49,012', '49,723'), ('一百八十四条', '一百八十五条'), ('十三万八千二百一十八字节', '十三万九千四百零一字节'), ('426,473', '428,122'), ('3,986', '3,666'), ('第十三轮', '第十四轮'), ('（333 与 332）', '（334 与 333）')]:
    assert R5.count(a) == 1, (a, R5.count(a))
    R5 = R5.replace(a, b)
assert R5.startswith('<tr><td>335</td>')
assert R5.count('round-335.md') == 1
ML.insert(k + 1, R5)

P1 = '    <p style="margin-top:14px">表已排到第 334 行'
P2 = '    <p style="margin-top:14px">表已排到第 333 行'
i1 = [j for j, l in enumerate(ML) if l.startswith(P1)]
assert len(i1) == 1, i1
i2 = [j for j, l in enumerate(ML) if l.startswith(P2)]
assert len(i2) == 1, i2
a = ML[i1[0]]
assert a.count('表已排到第 334 行') == 1 and a.count('落点与一句话都取自各轮自己的档案') == 1
ML[i1[0]] = a.replace('表已排到第 334 行', '表已排到第 335 行').replace('落点与一句话都取自各轮自己的档案', '第 335 行是 Round 336 补的，落点与一句话都取自各轮自己的档案')
b2 = ML[i2[0]]
assert b2.count('表已排到第 333 行') == 1 and b2.count('落点与一句话都取自各轮自己的档案') == 1
ML[i2[0]] = b2.replace('表已排到第 333 行', '表已排到第 334 行').replace('落点与一句话都取自各轮自己的档案', '第 334 行是 Round 335 补的，落点与一句话都取自各轮自己的档案')
out = '\n'.join(ML)
assert sum(1 for l in out.split('\n') if l.startswith('<tr><td>')) == heads0 + 1
assert out.count('<tr><td>') == subs0 + 1
print('map', len(m.encode()), '->', len(out.encode()), 'row', len(R5.encode()))

NP = ROOT / 'now.html'
n = NP.read_text()
assert len(n.encode()) == 22121, len(n.encode())
NL = n.split('\n')
assert NL[95].strip().startswith('<li><b>台账</b><span>')
led = NL[95]
for a, b in [('round-334.md', 'round-335.md'), ('二百九十九份', '三百份'), ('一百八十五条', '一百八十六条'), ('十三万九千四百零一字节', '十四万零五百二十字节'), ('第 334 行', '第 335 行')]:
    assert led.count(a) == 1, (a, led.count(a))
    led = led.replace(a, b)
NL[95] = led
uls = [j for j, l in enumerate(NL) if l.strip() == '<ul class="now">']
assert uls == [91, 105, 186], uls
u = uls[1]
assert NL[u + 1].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-334.md"')
c4 = NL[u + 1]
C5 = c4.replace('334', '\x01').replace('333', '334').replace('\x01', '335')
for a, b in [('二百九十九份', '三百份'), ('117,367', '118,344'), ('22,160', '22,121'), ('49,012', '49,723'), ('426,473', '428,122'), ('adb339e', 'd097095'), ('94ffe3d', '8d90b1f'), ('78f1f17', 'cc9c9cc'), ('f7f3e83', '6dce5dd'), ('3,986', '3,666'), ('35a9439', '323b580'), ('87ff9eb', 'a352e89')]:
    assert C5.count(a) == 1, (a, C5.count(a))
    C5 = C5.replace(a, b)
tailold = '；三处断言常数靠小补丁救回来，六笔数据一笔没返工。'
assert C5.count(tailold) == 1
tailnew = '；map 第 333 行台账句的份数与字节一并改回，两把尺这回分开写、一次就过。'
C5 = C5.replace(tailold, tailnew)
assert C5.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-335.md"><b>Round 335</b>' + U)
NL.insert(u + 1, C5)
drop = [j for j, l in enumerate(NL) if 'docs/rounds/round-331.md' in l]
assert len(drop) == 1, drop
assert NL[drop[0]].startswith('<li><a class="round"')
del NL[drop[0]]
out2 = '\n'.join(NL)
cards = [l for l in out2.split('\n') if l.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-')]
assert len(cards) == 4, len(cards)
assert [c.split('rounds/')[1][:9] for c in cards] == ['round-335', 'round-334', 'round-333', 'round-332']
assert len([c for c in cards if 'round-331' in c]) == 0
print('now', len(n.encode()), '->', len(out2.encode()), 'card', len(C5.encode()))

IP = ROOT / 'index.html'
i3 = IP.read_text()
assert len(i3.encode()) == 49723, len(i3.encode())
IL = i3.split('\n')
assert IL[126].lstrip().startswith('<b>Latest:</b> ')
assert IL[127].lstrip().startswith('十六页的正文都还在，')
assert IL[128].lstrip().startswith('分轮记录见第 334 轮 ')
SEG = ' Round 335 六笔、两仓：索引两页接上第 334 行、到 139,401 与 146,012（<code>d097095</code>）；站点三页一笔到 118,344 / 22,121 / 49,723（<code>8d90b1f</code>），map 补第 334 行、两段表后句一起推到 334 与 333，now 四卡换 334–331；四份描述型台账按现量口径分两支收口到 428,122（<code>cc9c9cc</code> / <code>6dce5dd</code>），建档 3,666（<code>323b580</code>），另在对账页表末补 R335 一行（<code>a352e89</code>）。另记：写新行前回上一轮建档对一眼它自己的台账句，map 第 333 行的份数与字节上一轮写成了一百八十四条 / 138,218，这一轮一并改回；两把尺这回分开写、一次就过。'
assert IL[126].endswith('。')
IL[126] = IL[126] + SEG
L3 = IL[128]
assert L3.count('334') == 3, L3.count('334')
IL[128] = L3.replace('第 334 轮 ', '第 335 轮 ').replace('round-334.md', 'round-335.md').replace('>round-334<', '>round-335<')
out3 = '\n'.join(IL)
assert out3.count('round-334') == 0
assert out3.count('round-335') == 2, out3.count('round-335')
print('index', len(i3.encode()), '->', len(out3.encode()), 'seg', len(SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MP.write_text(out)
NP.write_text(out2)
IP.write_text(out3)
