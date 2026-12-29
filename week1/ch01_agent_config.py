"""
ch01_agent_config.py
课程一 · 第1章：变量、类型与计算
主题：Agent 配置 + 类型转换 + 成本估算

练习目标：
1. 定义 Agent 配置变量（str / float / int / bool）
2. 用 type() 睇每个变量嘅类型
3. input() + float() 做类型转换
4. f-string 打印配置摘要
5. round() 处理成本估算
6. if 布尔逻辑
"""

# ========== 1. 定义 Agent 配置变量（先写假 key）==========
# TODO: 填入下面每个变量
model_name = ""      # str：模型名，例如 "gpt-4o-mini"
temperature = 0.0    # float：温度
max_tokens = 0       # int：最大 token
api_key = ""         # str：假 key，例如 "sk-xxxxxxxx"
base_url = ""        # str：API 地址
is_verbose = False   # bool：系咪输出详细日志

# ========== 2. 用 type() 打印每个变量类型 ==========
# TODO: print(type(...)) 逐个打印

# ========== 3. input() + float() 类型转换 ==========
# TODO: 叫用户输入新 temperature（字符串），转 float，再 + 0.1 打印
# 留意：0.9 + 0.1 可能有浮点精度问题，试下 round()

# ========== 4. f-string 打印配置摘要 ==========
# TODO: 用 f-string 一行一项打印上面所有配置

# ========== 5. 成本估算 + round() ==========
# TODO: estimated_cost = max_tokens * 0.000002，round() 保留 6 位小数

# ========== 6. 布尔逻辑 ==========
# TODO: if is_verbose: print("Agent 会输出详细日志")
