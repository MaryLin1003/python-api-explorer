# python-api-explorer

用 Python 学做一个 **API Lifecycle Agent** 嘅练习仓库。

> 目标唔系网页开发、唔系数据分析，系做 **AI Agent**：
> LLM + 工具调用 + 循环控制 + API 集成。

## 核心能力清单（所有练习围绕呢 7 样）
- API 调用（requests）
- JSON 处理（swagger / 响应）
- 工具函数（Agent tools）
- 循环控制（ReAct 循环）
- 异常处理（Agent 唔可以轻易崩）
- 环境变量（藏 API key）
- 类型标注 + 简单测试（工程化交付）

## 学习地图
| 目录 | 内容 | 对应章节 |
|------|------|----------|
| `week1/` | Python 基础 | Ch1 变量/类型 · Ch2 条件循环 · Ch3 函数 · Ch4 列表/字符串 |
| `week2/` | Python 进阶 | Ch5 字典/集合 · Ch6 名字对象 · Ch7 文件/JSON · Ch8 异常 |
| `week3/` | 工程化 + 并发 | Ch9 类 · Ch10 装饰器 · Ch11 类型/测试 · Ch12 async |
| `ds_algo/` | 数据结构（拣章） | Ch1 双指针 · Ch4 栈/队列 · Ch5 哈希 · Ch8 图 |

## 目录结构
```
python-api-explorer/
├── README.md            # 仓库总览 + 学习地图
├── knowledge_gaps.md    # 知识缺口表
├── week1/
│   ├── ch01_agent_config.py
│   ├── ch02_react_loop.py
│   ├── ch03_tool_functions.py
│   └── ch04_message_history.py
├── week2/
├── week3/
└── ds_algo/
```

## 学习流程
1. 学完一章 → 喺对应文件写 code
2. 交畀导师 → 整理 + README + 路径 + 知识缺口表 + Git Commit 模板
3. 提交到 GitHub
