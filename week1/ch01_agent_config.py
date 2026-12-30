"""
ch01_agent_config.py
课程一 · 第1章：变量、类型与计算
主题：Agent 配置 + 类型转换 + 成本估算

练习目标：
1. 定义 Agent 配置变量（str / float / int / bool）
2. 用 type() 睇每个变量嘅类型
3. 字符串 -> float 类型转换（真实 Agent 用 input()，而家先用硬编码模拟）
4. f-string 打印配置摘要
5. round() 处理成本估算
6. if 布尔逻辑
"""

# ========== 1. 定义 Agent 配置变量（先写假 key）==========
model_name = "gpt-4o-mini"                               # str：模型名
temperature = 0.9                                        # float：温度（0.9 本身已系 float，唔使再 float()）
max_tokens = 1024                                        # int：最大 token（1024 本身已系 int）
api_key = "sk-xxxxxxxx"                                  # str：假 key
base_url = "https://jsonplaceholder.typicode.com/todos/1"  # str：API 地址
is_verbose = True                                        # bool：系咪输出详细日志（改成 True 等你可以睇到 if 执行）

# ========== 2. 用 type() 打印每个变量类型 ==========
# Python 系「动态类型」：变量本身冇固定类型，靠 type() 睇佢指住嘅对象系咩
print("model_name  :", type(model_name))
print("temperature :", type(temperature))
print("max_tokens  :", type(max_tokens))
print("api_key     :", type(api_key))
print("base_url    :", type(base_url))
print("is_verbose  :", type(is_verbose))

# ========== 3. 类型转换：字符串 -> float ==========
# input() 返回嘅永远系「字符串」，要 float() 转成数字先可以做 + 0.1 运算。
# 非交互环境 input() 会读到启动命令，所以而家用硬编码字符串模拟输入。
input_temp = "0.9"                                  # 字符串，模拟用户输入
new_temperature = round(float(input_temp) + 0.1, 1)  # float() 转类型 -> +0.1 -> round() 处理浮点精度
print("新 temperature:", new_temperature)
# 小知识：0.9 + 0.1 喺二进制浮点会出 0.9999...，round() 帮我哋执返整齐

# ========== 4. f-string 打印配置摘要 ==========
# f-string 用 {} 直接嵌入变量，系最直观嘅字符串格式化方法
print(f"模型名: {model_name}")
print(f"温度: {temperature}")
print(f"最大 token: {max_tokens}")
print(f"API key: {api_key}")
print(f"API 地址: {base_url}")
print(f"输出详细日志: {is_verbose}")

# ========== 5. 成本估算 + round() ==========
# 假设每 1 token 成本 $0.000002，估算单次请求成本
estimated_cost = round(max_tokens * 0.000002, 6)
print(f"估算成本: ${estimated_cost}")

# ========== 6. 布尔逻辑 ==========
# is_verbose 系 bool，if 直接用佢判断；只有 True 先会打印
if is_verbose:
    print("Agent 会输出详细日志")
