"""
ch03_tool_functions.py
课程一 · 第3章：函数
主题：工具函数（def + 参数 + 返回值 + 作用域）

练习目标：
1. call_api(endpoint, method="GET") 返回 tuple 模拟响应
2. parse_response(response) 判断 status
3. format_tool_result(tool_name, result) 用 f-string
4. summarize(items) 返回多个值
5. 作用域：global 修改全局变量
6. 函数串函数
"""

# ========== 全局变量 ==========
TOOLBOX = ["get_config", "call_api"]

# ========== 1. call_api ==========
def call_api(endpoint, method="GET"):
    """模拟一次 API 调用，返回 (status, message, body)"""
    # TODO: return (200, "OK", endpoint)
    pass

# ========== 2. parse_response ==========
def parse_response(response):
    """如果 status == 200 返回 body，否则返回 None"""
    # TODO: response[0] == 200 就返回 response[2]
    pass

# ========== 3. format_tool_result ==========
def format_tool_result(tool_name, result):
    """返回 "[工具] tool_name -> result" """
    # TODO: 用 f-string
    pass

# ========== 4. summarize 返回多个值 ==========
def summarize(items):
    """返回 (总数, 平均值)"""
    # TODO: 计算总数同平均值，一次 return 两个
    pass

# ========== 5. 作用域演示 ==========
def add_tool(name):
    """用 global 修改 TOOLBOX"""
    # TODO: global TOOLBOX
    pass

# ========== 6. 函数串函数 ==========
# TODO: 调用 format_tool_result("get_config", parse_response(call_api("config")))
