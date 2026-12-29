"""
ch04_message_history.py
课程一 · 第4章：列表、元组与字符串
主题：消息历史（list / tuple / 字符串切片与方法）

练习目标：
1. 用 list 存消息，每条用 tuple (角色, 内容)
2. append() 追加新消息
3. 切片取最近 N 条
4. for 循环格式化打印
5. 字符串方法 strip / split / join
6. tuple 不可变观察
"""

# ========== 1. 建立消息历史 ==========
history = [
    ("user", "帮我查 API 列表"),
    ("assistant", "好，我调用 list_apis 工具"),
    ("tool", "返回 3 个 API"),
]

# ========== 2. append 追加 ==========
# TODO: history.append(("assistant", "查到以下 3 个 API"))

# ========== 3. 切片取最后 2 条 ==========
# TODO: recent = history[-2:]

# ========== 4. 循环格式化打印 ==========
# TODO: for role, content in history: print(f"{role}: {content}")

# ========== 5. 字符串方法 ==========
# TODO: 将全部内容拼成一个长 prompt，用 strip / split / join 处理

# ========== 6. tuple 不可变 ==========
# TODO: 试下 history[0][0] = "system"，观察会点，用注释记低你嘅发现
