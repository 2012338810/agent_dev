# D3/Q4 实验：falsy 判定——空容器和 None 的区别
for ans in [[], {}, set(), "", 0, None, [1]]:
    if ans:
        print(repr(ans), "-> 真，走 if")
    else:
        print(repr(ans), "-> 假，走 else")

# if cases: 与 if cases is not None: 的分岔点：值为"假但不是 None"时
empty = []
print("空列表：if empty ->", bool(empty), "；empty is not None ->", empty is not None)
