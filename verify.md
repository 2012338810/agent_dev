# 验证记录

> 规则：每天 30 分钟，先合上所有资料口答 3 题，再只查答错的题。
> `✅` 能用自己的话讲清并举例 / `🟡` 讲得出名词讲不清为什么 / `❌` 说不出或说错。
> 同一题连续两次 ❌ 必须周末重学；每周 ❌ 超过 8 个，本周判「未达标」。
> 只写「一句话答案 + 边界条件」，复述原文不算掌握。

## 预热（2026-11-17，旧 13 周计划，不计入 18 周）

> 环境口径：当时用 conda `py311`（`D:\ANACONDA\envs\py311`，Python 3.11.18）；11-18 起项目改用 `.venv`（当前 3.14.4）。

### 11-17 · 环境、仓库、第一次提交

- Q1 `py311` 里装的包，系统 Python（3.14）能不能 import？为什么？
  - 答（11-17 首答）：不能，py311 是独立的环境，与系统的 3.14 互不共通。
  - 答（11-18 重答）：conda 通过 `sys.path` 和 `sys.prefix` 控制包位置，py311 的包由 `conda activate` 控制的 PATH 和 `sys.prefix` 管理。
  - 判定：🟡 连续两次 🟡（按规则第三次仍 🟡 视同 ❌，进周末重学）
  - 待补：顺序反了——`activate` 只改 PATH，让 `python` 指向 `envs\py311\python.exe`；这个解释器启动后**自报** `sys.prefix = D:\ANACONDA\envs\py311`，于是把 `<prefix>\Lib\site-packages` 加进 `sys.path`。3.14 的解释器算出的是 `C:\Python314`，路径里根本没有 py311 那份，所以 import 不到。`sys.path` 是结果，不是开关。
- Q2 为什么 `.gitignore` 必须在第一次 commit 之前写好？
  - 答（11-17 首答）：不在第一次 commit 前写好，可能会导致部分应该被忽略的文件被 commit 上去。
  - 答（11-18 重答）：首次 commit 决定追踪状态；之后再加规则无法取消已有追踪，因为追踪状态是第一次 commit 就定下来的。
  - 判定：✅ 11-18 重答通过（补一句：已跟踪的要 `git rm --cached` 摘；进历史后 `git show` 仍能取出）
- Q3 `pip` 和 `python -m pip` 有什么区别，什么时候后者更安全？
  - 答：`python -m pip` 用当前环境下的 python 去执行；直接 `pip` 用的是 PATH 里的第一个解释器，可能装到别的环境，导致包装不到要用它的地方。
  - 判定：✅ 机制与场景都对

---

## 第 1 周（2026-11-24 ~ 11-30）

### D1（11-24 周二）· 环境与仓库 —— 验收通过
- 验收：`.venv`（3.14.4）复跑 `learning/month_1/week_1/day_1/test.py` 输出正常；仓库提交历史完整
- 虚拟环境机制口答：采用预热 Q1 的补齐答案（`activate` 改 PATH → 解释器自报 `sys.prefix` → `site-packages` 进 `sys.path`），能完整复述
- 附带完成：仓库对齐 18 周计划（README、学习周历、手撕记录、预热归档）

### D2（11-24 周二提前完成）· 字符串、列表、字典、集合
- Q1 `s.strip()`、`s.replace()` 调用后 `s` 本身变了吗？字符串为什么没有原地修改的方法？
  - 答：都不改变 `s`，返回新对象；`strip()` 返回新字符串（≠ 返回列表的 `split()`）。不可变的原因：哈希稳定才能当字典键、共享安全、可缓存驻留。
  - 边界：`s.strip()` 单独一行无效，必须 `s = s.strip()` 重新绑定。
  - 判定：✅（首答 🟡，补答哈希/共享/缓存后通过）
- Q2 `list.sort()` 和 `sorted(x)` 的返回值与副作用分别是什么？要按优先级给用例（字典列表）排序，`key` 怎么写？
  - 答：`sort()` 原地修改、返回 `None`（刻意设计）；`sorted()` 不动原列表、返回新列表。`key=lambda case: RANK[case["priority"]]`，`RANK = {"高": 0, "中": 1, "低": 2}`——`case[0]` 是拿整数当字典键；不映射会按 Unicode 码点排。
  - 边界：`new = old.sort()` 得到 `None`。
  - 判定：✅（首答 🟡，补答映射原理后通过）
- Q3 按标题查用例：列表逐个判断 vs 先把标题做成字典键再查，复杂度差在哪？什么时候值得先建这个索引？
  - 答：O(n) vs 平均 O(1)；数据量大、查询高频时值得一次性建索引摊薄成本。
  - 边界：哈希冲突会退化；索引要随数据同步更新，否则查到过期数据（D27 数据库索引同一权衡）。
  - 判定：✅

### D3（11-25 排期，11-26 编码完成）· 条件、循环、函数、返回值 —— 代码验收通过，口答欠账
- 代码验收全过：validate_case / count_stats / filter_cases，坏用例三雷全中，详见 day_3
- 三题口答**未答**（falsy 与 `is not None`、卫语句与多值返回、break/continue/循环 else），题目见 [day_3/VERIFY.md](learning/month_1/week_1/day_3/VERIFY.md)

### D4（12-01 完成）· 文本、JSON 读写和路径处理
- Q1 `open()` 为什么必须显式写 `encoding="utf-8"`？
  - 答：Windows 中文系统不指定时默认 GBK（跟区域设置走），用 GBK 解 UTF-8 字节 → 乱码；写不指定则落盘 GBK 字节，别人按 UTF-8 读同样乱——乱码是双向的。Linux/macOS 默认 UTF-8，所以跨机器必须钉死编码。
  - 判定：✅
- Q2 `json.load` 和 `json.loads` 的区别？`ensure_ascii=False` 和 `indent=2` 各管什么？
  - 答：load/loads 都是"进 Python"——load 吃文件对象、loads 吃字符串，输出都是 Python 对象（对象→dict、数组→list）；dump/dumps 反方向。ensure_ascii=False 让中文原样不转义；indent=2 缩进格式化。
  - 边界：loads 输出不一定是字典，JSON 数组转出 list。
  - 判定：✅（首答 🟡：loads 输出错说成字符串对象，补答两轮通过）
- Q3 `with open(...)` 比手动 open/close 好在哪？为什么用 `pathlib.Path` 拼路径？
  - 答：with 在块结束时关闭文件，**中途抛异常也会关**（自动 try/finally），手动 close 遇异常永远执行不到；pathlib 的 `/` 自动处理分隔符、路径是对象带方法，并避开 Windows 反斜杠转义坑（`\n` `\t`）。
  - 判定：✅（首答 🟡：漏异常场景，补答通过）
- 代码验收 1～5 全过：读回一致、中文真实 UTF-8、update 生效、假 id 不动文件、假路径不崩（详见 day_4/VERIFY.md）
