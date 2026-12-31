# Week 1 · Python 基础（Ch1–Ch4）

## Ch01 · 变量、类型与计算 —— `ch01_agent_config.py`

### 今日学到咩
- Python 系**动态类型**语言：变量冇固定类型，靠 `type()` 睇佢指住嘅对象系咩（str / float / int / bool）
- `float()` / `int()` 可以做**类型转换**；`input()` 返回嘅永远系字符串，要转先可以计数
- **f-string**（`f"{变量}"`）系最直观嘅字符串格式化方法
- `round(x, n)` 控制小数位，同时解决浮点精度问题
- `if` 可以直接判断 bool 变量

### 遇到咩错
1. **`ValueError: could not convert string to float: '...python.exe ...ch01_agent_config.py'`**
   `input()` 读唔到键盘输入，反而读到「启动命令」本身（非交互环境问题）
2. **浮点精度**：`0.9 + 0.1` 输出唔系整齐 `1.0`，而系 `0.9999999...`
3. **冗余类型转换**：`float(0.9)`、`int(1024)`——字面量本身已经带类型，唔使再转

### 点样解决
1. 改用硬编码字符串 `input_temp = "0.9"` 模拟输入（非交互环境嘅稳妥做法）
2. 用 `round(..., 1)` 执返整齐小数
3. 直接写 `0.9`、`1024`

### 核心知识点
- 四种基本类型：`str` / `float` / `int` / `bool`
- `type()` 查看类型
- `float()` / `int()` 类型转换
- f-string 格式化
- `round()` 控制精度
- bool + `if` 判断

## Ch02 · 条件与循环 —— `ch02_react_loop.py`

### 今日学到咩
- `for action in actions:` 逐个遍历列表
- `while step < max_steps:` 条件成立先继续，配 `step += 1` 做计数器
- `if / elif / else` 做多分支决定（ReAct 嘅 Thought / Action / Observation / Final Answer）
- `break` 提早结束成个循环；`continue` 只跳过呢一轮
- **falsy 概念**：空字符串 `""`、空列表 `[]`、`None`、`0` 喺 `if` 入面当 `False`，所以 `if not action:` 就系「检查系咪空」
- **Python 由上到下逐行执行**：变量一定要「先定义、后使用」

### 遇到咩错
1. **`NameError: name 'max_steps' is not defined`**
   `max_steps = 5` 写咗喺用佢嘅 `while` 之后，行到嗰度仲未定义
2. **「为空才跳」点知系空？**
   一开始写 `if i == 2` 系硬编码，唔算「检查为空」→ 要用 `if not action:` 先真正检查

### 点样解决
1. 将 `question` / `max_steps` 搬去文件最顶（使用之前）
2. 用 `if not action:` 配合含空字符串嘅列表 `["思考", "", "查工具", "", "观察结果"]`

### 核心知识点
- `for` / `while` 循环
- `if / elif / else`
- `break` vs `continue`
- falsy 值：`""`、`[]`、`None`、`0`
- 计数器 + 上限 = 防死循环
- 变量先定义后使用
