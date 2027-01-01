import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
U = '\u3000'

MP = ROOT / 'map.html'
m = MP.read_text()
assert len(m.encode()) == 119315, len(m.encode())
ML = m.split('\n')
heads0 = sum(1 for l in ML if l.startswith('<tr><td>'))
subs0 = m.count('<tr><td>')
assert heads0 == 223 and subs0 == 347, (heads0, subs0)
assert len([l for l in ML if l.startswith('<tr><td>335</td>')]) == 1
k = [j for j, l in enumerate(ML) if l.startswith('<tr><td>335</td>')][0]
assert ML[k + 1] == '    </table>'
assert ML[k].count('334–330') == 1
ML[k] = ML[k].replace('334–330', '334–331')
base = ML[k]
assert len(base.encode()) == 902
R6 = base.replace('335', '\x01').replace('334', '335').replace('\x01', '336')
for a, b in [('139,401', '140,520'), ('146,012', '147,213'), ('118,344', '119,315'), ('22,121', '22,114'), ('49,723', '50,441'), ('428,122', '429,804'), ('3,666', '4,072'), ('一百八十五条', '一百八十六条'), ('十三万九千四百零一字节', '十四万零五百二十字节'), ('第十四轮', '第十五轮'), ('335–331', '335–332')]:
    assert R6.count(a) >= 1, (a, 0)
    R6 = R6.replace(a, b)
assert R6.startswith('<tr><td>336</td>')
assert R6.count('round-336.md') == 1
assert R6.count('335–332') == 1
ML.insert(k + 1, R6)

P1 = '    <p style="margin-top:14px">表已排到第 335 行'
P2 = '    <p style="margin-top:14px">表已排到第 334 行'
i1 = [j for j, l in enumerate(ML) if l.startswith(P1)]
assert len(i1) == 1, i1
i2 = [j for j, l in enumerate(ML) if l.startswith(P2)]
assert len(i2) == 1, i2
a = ML[i1[0]]
assert a.count('表已排到第 335 行') == 1 and a.count('落点与一句话都取自各轮自己的档案') == 1
ML[i1[0]] = a.replace('表已排到第 335 行', '表已排到第 336 行').replace('落点与一句话都取自各轮自己的档案', '第 336 行是 Round 337 补的，落点与一句话都取自各轮自己的档案')
b2 = ML[i2[0]]
assert b2.count('表已排到第 334 行') == 1 and b2.count('落点与一句话都取自各轮自己的档案') == 1
ML[i2[0]] = b2.replace('表已排到第 334 行', '表已排到第 335 行').replace('落点与一句话都取自各轮自己的档案', '第 335 行是 Round 336 补的，落点与一句话都取自各轮自己的档案')
out = '\n'.join(ML)
assert sum(1 for l in out.split('\n') if l.startswith('<tr><td>')) == heads0 + 1
assert out.count('<tr><td>') == subs0 + 1
print('map', len(m.encode()), '->', len(out.encode()), 'row', len(R6.encode()))

NP = ROOT / 'now.html'
n = NP.read_text()
assert len(n.encode()) == 22114, len(n.encode())
NL = n.split('\n')
assert NL[95].strip().startswith('<li><b>台账</b><span>')
led = NL[95]
for a, b in [('round-335.md', 'round-336.md'), ('三百份', '三百零一份'), ('一百八十六条', '一百八十七条'), ('十四万零五百二十字节', '十四万一千七百零一字节'), ('第 335 行', '第 336 行')]:
    assert led.count(a) == 1, (a, led.count(a))
    led = led.replace(a, b)
NL[95] = led
uls = [j for j, l in enumerate(NL) if l.strip() == '<ul class="now">']
assert uls == [91, 105, 186], uls
u = uls[1]
assert NL[u + 1].startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-335.md"')
c5 = NL[u + 1]
assert len(c5.encode()) == 570
C6 = c5.replace('335', '\x01').replace('334', '335').replace('\x01', '336')
for a, b in [('三百份', '三百零一份'), ('118,344', '119,315'), ('22,121', '22,114'), ('49,723', '50,441'), ('428,122', '429,804'), ('d097095', 'a0040dc'), ('8d90b1f', '0f1a5b1'), ('cc9c9cc', '9b7fa2a'), ('6dce5dd', 'bf51ee1'), ('3,666', '4,072'), ('323b580', 'f4d404b'), ('a352e89', '38a97ec')]:
    assert C6.count(a) == 1, (a, C6.count(a))
    C6 = C6.replace(a, b)
tailold = '；map 第 333 行台账句的份数与字节一并改回，两把尺这回分开写、一次就过。'
assert C6.count(tailold) == 1
tailnew = '；按模板改数时断言要写替换后的样子，一个档名在一行里占两处、合计各页出现一至四次。'
C6 = C6.replace(tailold, tailnew)
assert C6.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-336.md"><b>Round 336</b>' + U)
NL.insert(u + 1, C6)
drop = [j for j, l in enumerate(NL) if 'docs/rounds/round-332.md' in l]
assert len(drop) == 1, drop
assert NL[drop[0]].startswith('<li><a class="round"')
del NL[drop[0]]
out2 = '\n'.join(NL)
cards = [l for l in out2.split('\n') if l.startswith('<li><a class="round" href="https://github.com/AWEsome639/AWEsome639/blob/main/docs/rounds/round-')]
assert len(cards) == 4, len(cards)
assert [c.split('rounds/')[1][:9] for c in cards] == ['round-336', 'round-335', 'round-334', 'round-333']
assert len([c for c in cards if 'round-332' in c]) == 0
print('now', len(n.encode()), '->', len(out2.encode()), 'card', len(C6.encode()))

IP = ROOT / 'index.html'
i3 = IP.read_text()
assert len(i3.encode()) == 50441, len(i3.encode())
IL = i3.split('\n')
assert IL[126].lstrip().startswith('<b>Latest:</b> ')
assert IL[127].lstrip().startswith('十六页的正文都还在，')
assert IL[128].lstrip().startswith('分轮记录见第 335 轮 ')
SEG = ' Round 336 六笔、两仓：索引两页接上第 335 行、到 140,520 与 147,213（<code>a0040dc</code>）；站点三页一笔到 119,315 / 22,114 / 50,441（<code>0f1a5b1</code>），map 补第 335 行、两段表后句一起推到 335 与 334，now 四卡换 335–332；四份描述型台账按现量口径分两支收口到 429,804（<code>9b7fa2a</code> / <code>bf51ee1</code>），建档 4,072（<code>f4d404b</code>），另在对账页表末补 R336 一行（<code>38a97ec</code>）。另记：按模板改数时断言要写替换后的样子；map 第 335 行那张卡的范围上一轮写成 334–330，这一轮改回 334–331。'
assert IL[126].endswith('。')
IL[126] = IL[126] + SEG
L3 = IL[128]
assert L3.count('335') == 3, L3.count('335')
IL[128] = L3.replace('第 335 轮 ', '第 336 轮 ').replace('round-335.md', 'round-336.md').replace('>round-335<', '>round-336<')
out3 = '\n'.join(IL)
assert out3.count('round-335') == 1, out3.count('round-335')
assert out3.count('round-336') == 2, out3.count('round-336')
print('index', len(i3.encode()), '->', len(out3.encode()), 'seg', len(SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MP.write_text(out)
NP.write_text(out2)
IP.write_text(out3)
