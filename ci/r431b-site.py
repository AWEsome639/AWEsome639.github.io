#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R431 站点笔订正：`now.html` 台账句里的补记页字节写成了「二百三十三万三千七百四十五」，
多了一枚「百」。本笔只改这一处，改回「二十三万三千七百四十五」，并核三页字节与 sha1。

只动 now.html，map 与 index 只核不改。DRY=1 只打印不落盘。
"""
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / 'map.html'
NOW = ROOT / 'now.html'
INDEX = ROOT / 'index.html'

NL = chr(10)

EXPECT = {
    'map.html': (188026, '9c005b6418ee991e028776ce2be5ee82d3461e2b'),
    'now.html': (21812, 'fa260f00aa61bcc2be40846e3bb2783d11460367'),
    'index.html': (88516, '09f51e4d3df3dd0462d4d9981438cddecc9821dd'),
}

WRONG = '二百三十三万三千七百四十五字节'
RIGHT = '二十三万三千七百四十五字节'

NOW_AFTER = (21806, '0f0765526882c35c5be0a3b8abf1d64ce1c05e22')


def main() -> int:
    dry = os.environ.get('DRY') == '1'
    raw = {}
    for f in (MAP, NOW, INDEX):
        raw[f.name] = f.read_text(encoding='utf-8')
    for name in ('map.html', 'now.html', 'index.html'):
        size, sha = EXPECT[name]
        got = len(raw[name].encode())
        print('%s 改前 %d 字节' % (name, got))
        assert got == size, '%s 改前字节不是 %d' % (name, size)
        if name != 'now.html':
            h = hashlib.sha1(raw[name].encode()).hexdigest()
            assert h == sha, '%s 改前 sha1 不是 %s（是 %s）' % (name, sha, h)

    txt = raw['now.html']
    assert txt.count(WRONG) == 1, txt.count(WRONG)
    fixed = txt.replace(WRONG, RIGHT)
    assert fixed.count(WRONG) == 0 and fixed.count(RIGHT) == 1
    size1 = len(fixed.encode())
    sha1 = hashlib.sha1(fixed.encode()).hexdigest()
    print('now.html：%d → %d（%+d），sha1 %s' % (len(txt.encode()), size1, size1 - len(txt.encode()), sha1))
    assert size1 == NOW_AFTER[0], size1
    assert sha1 == NOW_AFTER[1], sha1
    assert fixed.count('已排到第 427 行') == 1
    assert fixed.count('round-430.md') == 2 and fixed.count('共三百九十五份') == 1

    if dry:
        print('DRY：不落盘')
        return 0
    NOW.write_text(fixed, encoding='utf-8')
    print('已落盘')
    return 0


if __name__ == '__main__':
    sys.exit(main())
