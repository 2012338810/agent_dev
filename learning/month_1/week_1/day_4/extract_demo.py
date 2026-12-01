# -*- coding: utf-8 -*-
"""演示：从一个 JSON 文件里把多个值抽成列表，写到另一个文件。"""
import json
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "data" / "requirement.json"

# ---------- 第 1 步：读进来 ----------
with SRC.open("r", encoding="utf-8") as f:
    data = json.load(f)          # 顶层是数组 -> list[dict]

# ---------- 第 2 步：抽成列表 ----------
titles = [item["title"] for item in data]          # 单列值
pairs  = [(item["id"], item["title"]) for item in data]  # 多列成对

# ---------- 第 3 步：写到另一个文件 ----------
out_json = HERE / "out_titles.json"
with out_json.open("w", encoding="utf-8") as f:
    json.dump(titles, f, ensure_ascii=False, indent=2)

out_txt = HERE / "out_titles.txt"
out_txt.write_text("\n".join(titles), encoding="utf-8")

print("titles =", titles)
print("pairs  =", pairs)
print(f"已生成: {out_json}")
print(f"已生成: {out_txt}")
