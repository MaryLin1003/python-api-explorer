"""
ch02_react_loop.py
课程一 · 第2章：条件与循环
主题：ReAct 循环雏形（while + if/elif/else + break）

练习目标：
1. for 循环遍历动作列表
2. while 循环 + 计数器（防死循环）
3. if/elif/else 决定 Agent 状态
4. break 结束循环、continue 跳过
"""

question = "API 嘅 base_url 系咩？"
max_steps = 5

# ========== 1. for 循环遍历动作列表 ==========
# TODO: actions = ["思考", "查工具", "观察结果", "给答案"]
#       用 for 逐个打印

# ========== 2-4. while 循环 + if/elif/else ==========
# TODO: step = 0
#       while step < max_steps:
#           按 step 打印 Thought / Action / Observation / Final Answer
#           到 Final Answer 就 break
#           step += 1

# ========== 5. continue 演示 ==========
# TODO: 例如某步系「空」就 continue 跳过

# ========== 6. 防死循环 ==========
# TODO: 计数到 max_steps 上限都要 break（Agent 唔可以无限 loop）
