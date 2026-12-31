# 站点仓的 `ci/` 层

这一层放的是「改页面正文」的载荷，与主页仓 `docs/ci/` 同一套写法，只是路径不同。读它之前先知道一件事：这里的 `.py` 只是文本，谁都不会自己跑；真正按下开始的，是 `.github/workflows/` 里那支 runner。

## 两层分工

- `ci/<round>-<name>.py`：纯脚本，自带尺子（`EXPECT`）、断言（每处 `count == 1`）与改动清单（`OPS`）。改它、重推它，都不会触发任何运行。
- `.github/workflows/r<round>-run-<name>.yml`：runner。`on.push.paths` 只盯它自己这一支，`permissions: contents: write`，跑起来三件事：执行载荷、提交、推回 `main`。

## 为何拆两层

R291 曾将载荷直接塞进 workflow 的 `run:` 块，每改一次载荷就跟着触发一次，改三轮空跑三轮。分开之后，载荷随便改、随便重推，不落一个多余的运行；只有新建 runner 的那一笔才算「按下开始」。

## 载荷三段

1. **尺子**：`EXPECT = {路径: (字节数, 内容 sha1)}`，先断言手头的稿就是预期那一版，避免在已经变过的正文上盲目替换。
2. **改动**：`OPS = {路径: [(旧串, 新串)]}`，每处都要求 `count == 1`，多一处少一处都直接抛错——宁可不落，也不要落半截。
3. **写回**：`read_text(encoding='utf-8')` → 逐处 `replace` → `write_text`，末尾打印新旧字节数，供 runner 日志对账。

## runner 读法

`python3 ci/<round>-<name>.py` 从仓根跑，载荷里的路径也都是仓根相对路径，两边不必再缩进、也不必切目录。之后四句固定：`git config user.name`、`git config user.email`、`git add -A` 与 `git commit`，末了 `git push` 套三回 retry（`sleep 5` 后 `git pull --rebase`）。少了这四句，运行回执照样是 success，仓里却一笔不多。

## 推上去核什么

1. `git log --format='%h %s'` 看有没有数据提交，只认这个；
2. `git ls-tree -l FETCH_HEAD <path>` 量新字节，与载荷打印的数对上；
3. 取回载荷与本地稿 `cmp`，全等才说明推上去的字节与干跑那一份是同一份；
4. 页面里新加的那一行，`git show FETCH_HEAD:<path>` 里搜得到。

## 站点仓与主页仓之别

主页仓的载荷在 `docs/ci/`，站点仓在 `ci/`。写错仓会先报 `FileNotFoundError`，别当成数据问题。站点仓的页面都是单文件 HTML，载荷按行定位（`startswith` 找末行、`class="round"` 找卡片块）比超长锚串稳：行首一判就能拿到整块，不必将整行原文抄进载荷。

## 现在有哪几支

R293 两支（`r293-site.py` 改 map 与 now、`r293-ih.py` 改首页），R294 三支（`r294-site.py`、`r294-ih.py`、`r294-pf.py`）。上一轮的载荷留着不动，当作写法样例；它们各自的 runner 都已跑过，再推也不会重跑。
