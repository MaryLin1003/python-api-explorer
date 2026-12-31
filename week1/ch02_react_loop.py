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
actions = ["思考", "查工具", "观察结果", "给答案"]
for action in actions:
    print(action)

# ========== 2-4. while 循环 + if/elif/else + break ==========
# ReAct 循环：思考 -> 行动 -> 观察 -> 给答案；step 计数，到 max_steps 自动停（防死循环）
step = 0
while step < max_steps:
    if step <= 1:
        print(f"[step{step}] thought: 我需要查配置")
    elif step == 2:
        print(f"[step{step}] action: 调用 get_config 工具")
    elif step == 3:
        print(f"[step{step}] observation: base_url = https://api.example.com")
    else:
        print(f"[step{step}] final answer: 答案系 https://api.example.com")
        break
    step += 1

# ========== 5. continue 演示：遇到「空」就跳过 ==========
# 空字符串 "" 系 falsy：not action 为 True -> continue 跳过
print("\ncontinue 演示：")
sample_actions = ["思考", "", "查工具", "", "观察结果"]
for action in sample_actions:
    if not action:
        continue
    print(f"处理动作: {action}")

# ========== 6. 防死循环 ==========
# 靠 while 条件 (step < max_steps) + 每轮 step += 1 两个保险
print("\n循环安全结束（冇死循环）")
