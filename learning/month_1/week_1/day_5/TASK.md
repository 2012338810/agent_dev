# D5 任务书：异常处理

> 背景：D4 的 `load_cases` 用 `if not os.path.exists(...)` 提前挡住"文件不存在"——但文件存在、内容却是坏的 JSON 时，程序照样崩。今天学 Python 的正式答案：`try / except`。这也是任务书在 D4 埋的伏笔："先用 `if` 顶住，D5 学完异常再改造成 `raise`，体会两种风格的差别"。
>
> 建议用时：学习 45 分钟，编码 135 分钟，验收 45 分钟，记录 15 分钟。

## 学习清单（45 分钟）

- `try / except / else / finally` 四段各自的执行时机
- 认识会在你项目里真实发生的异常：`FileNotFoundError`、`json.JSONDecodeError`、`KeyError`、`TypeError`、`ValueError`
- `raise` 主动抛出；异常对象的消息（`str(e)`）
- 两种风格：**LBYL**（Look Before You Leap，先 `if` 检查再动手）vs **EAFP**（Easier to Ask Forgiveness than Permission，先干，出错了再接住）

## 第一部分：准备故障现场

新建 `learning/month_1/week_1/day_5/storage_safe.py`（复制 D4 的 `storage.py` 起步）。在 `data\` 里故意造一个坏文件：

- `data\broken.json` —— 内容是合法 JSON 被截断的样子，比如 `{"id": "TC-001", "title":` （半截）

## 第二部分：改造四个函数

### 1. `load_cases(path)` → try/except 版

- 去掉 `os.path.exists` 的 if 检查，改成 EAFP：直接 open，`except FileNotFoundError` 给中文提示、返回 `None`
- `json.load` 包住 `except json.JSONDecodeError`：提示"文件不是合法 JSON"并说明**坏在第几行第几列**（异常对象里有位置信息，查一下怎么取），返回 `None`
- 想一想：原来 if 版挡不住坏 JSON（存在性检查过了，load 才崩），try 版一个不漏——这就是两种风格的实力差

### 2. `save_cases(path, cases)` → 加异常

- 写文件失败（比如 path 指向不存在的目录）时接住 `FileNotFoundError` / `OSError`，提示而不是崩

### 3. `update_case(path, case_id, updates)` → 找不到时 raise

- 找不到 id 时**不再返回 `False`，改为 `raise` 一个异常**（`ValueError("用例不存在: TC-999")`）
- 这是 D4 任务书预告的对比：返回值报错（调用方容易忽略）vs 异常报错（想忽略必须显式写 try）
- 调用方在 `main` 里 `try ... except ValueError` 接住并打印

### 4. `load_requirements(path)` → 同 1 改造

## 第三部分：验收（`__main__` 里演示四种命运）

1. 好路径 → 正常读出 5 条，跑 validate
2. 不存在的路径 → 中文提示"文件不存在"，返回 `None`，**不崩**
3. `data\broken.json` → 中文提示"JSON 格式错误（第 x 行第 y 列附近）"，返回 `None`，**不崩**
4. `update_case` 找 TC-999 → raise 被 main 接住、打印清晰信息，**不崩**

运行命令：

```powershell
.\.venv\Scripts\python.exe learning\month_1\week_1\day_5\storage_safe.py
```

## 完成标准

- [ ] 验收 1～4 全过，全程无裸 traceback
- [ ] 不看资料能说出：try/except/else/finally 的执行顺序；LBYL 和 EAFP 各适合什么
- [ ] `VERIFY.md` 三题口答
- [ ] `NOTES.md` 写 5 行，同步根目录档案，`git commit`

## 提示（卡住 20 分钟以上再看）

- 骨架：`try: ... except FileNotFoundError as e: print("文件不存在：", e); return None`
- `json.JSONDecodeError` 有 `.lineno` / `.colno` 属性（它继承自 ValueError）
- except 要**窄**：只接预期的异常类型。`except Exception` 一把抓是坏习惯——把没想到的 bug 也吞了
- 改造完和 D4 的 if 版对比着看：哪种错误处理写起来更省、哪种更防呆
