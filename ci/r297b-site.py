import io, subprocess

p = "now.html"
s = io.open(p, encoding="utf-8").read()
A = "一百四十七行、八万六千三百九十六字节，已排到第 296 行"
B = "一百四十七行、八万六千三百九十字节，已排到第 296 行"
assert s.count(A) == 1, "anchor count=%d" % s.count(A)
s = s.replace(A, B, 1)
assert s.count(B) == 1 and s.count(A) == 0
io.open(p, "w", encoding="utf-8", newline="").write(s)
subprocess.check_call(["git", "add", "now.html"])
subprocess.check_call(["git", "commit", "-m", "site: now ledger byte fix to 86,390"])
subprocess.check_call(["git", "push", "origin", "main"])
