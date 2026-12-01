# -*- coding: utf-8 -*-
"""演示：向 JSON 文件追加一条用例（读 -> append -> 写回）。"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "data", "cases_os_demo.json")   # 演示副本，别动真 cases.json

new_case = {
    "id": "TC-008",
    "title": "追加的用例",
    "priority": "高",
    "steps": ["打开登录页", "输入错误密码", "点击登录"],
    "expected": "提示密码错误",
}

# 1. 读
with open(SRC, "r", encoding="utf-8") as f:
    cases = json.load(f)
print("追加前条数:", len(cases))

# 2. 加
cases.append(new_case)

# 3. 写回
with open(SRC, "w", encoding="utf-8") as f:
    json.dump(cases, f, ensure_ascii=False, indent=2)

# 验证：重新读一遍
with open(SRC, "r", encoding="utf-8") as f:
    back = json.load(f)
print("追加后条数:", len(back))
print("最后一条:", back[-1]["id"], back[-1]["title"], back[-1]["priority"])
