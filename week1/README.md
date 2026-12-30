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
