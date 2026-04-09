# MyLangChain

LangChain 入门学习与实践项目，包含智能体开发示例和 Python GUI 应用。

## 项目简介

本项目主要用于学习和实践 LangChain 框架，包括：

- LangChain 基础概念学习
- 工具调用（Tool Calling）的两种实现方式
- Agent 智能体开发
- 智谱AI（GLM-4）集成
- Python GUI 应用开发（Tkinter）

## 功能特性

### 1. 天气查询智能体

- 支持城市天气查询
- 集成高德地图天气 API
- 提供模拟天气数据接口

### 2. 工具调用方式对比

- **手动工具调用** (`bind_tools`)：底层实现，完全控制
- **Agent 方式** (`create_agent`)：高层封装，自动处理

### 3. GUI 应用

- 基于 Tkinter 的图形界面
- 支持城市天气查询
- 简洁友好的用户交互

## 项目结构

```
mylangchain/
├── agents/                  # 智能体模块
│   └── get_weather_agent.py # 天气查询智能体
├── demo/                    # 示例代码
│   ├── base0.py            # bind_tools 手动工具调用示例
│   └── base1.py            # create_agent 自动工具调用示例
├── tools/                   # 工具模块
│   └── get_weather.py      # 天气查询工具
├── get_city_code.py         # 城市代码查询工具
├── search_weather_gui.py    # GUI 天气查询应用
├── init_model_comparison.py # 模型初始化方式对比
├── tool_calling_comparison.py # 工具调用方式对比
├── AMap_adcode_citycode.xlsx # 城市代码数据
├── .env.example             # 环境变量示例
└── pyproject.toml           # 项目配置
```

## 快速开始

### 环境要求

- Python >= 3.14
- uv 包管理器（推荐）

### 安装依赖

```bash
# 使用 uv 安装依赖
uv sync

# 或使用 pip
pip install -r requirements.txt
```

### 配置环境变量

1. 复制环境变量示例文件：

```bash
cp .env.example .env
```

2. 编辑 `.env` 文件，填入您的 API 密钥：

```env
# 智谱AI API Key (https://bigmodel.cn)
ZHIPUAI_API_KEY=your_zhipuai_api_key

# 高德地图 API Key (https://lbs.amap.com/)
AMAP_API_KEY=your_amap_api_key
```

### 运行示例

#### 1. 运行命令行示例

```bash
# 手动工具调用示例
python demo/base0.py

# Agent 自动工具调用示例
python demo/base1.py
```

#### 2. 运行 GUI 应用

```bash
python search_weather_gui.py
```

## 核心概念

### 工具调用方式对比

#### 方式1: bind_tools (手动方式)

```python
from langchain_openai import ChatOpenAI
from langchain.tools import tool

# 定义工具
@tool
def get_weather(city: str) -> str:
    """获取天气信息"""
    return f"{city}的天气: 晴朗"

# 绑定工具
llm = ChatOpenAI(model="glm-4", ...)
model_with_tools = llm.bind_tools([get_weather])

# 手动处理工具调用
response = model_with_tools.invoke(messages)
if response.tool_calls:
    # 执行工具
    # 添加结果到消息历史
    # 再次调用模型
```

#### 方式2: create_agent (Agent方式)

```python
from langchain.agents import create_agent

# 创建 Agent
agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt="你是一个天气助手"
)

# 自动处理工具调用
result = agent.invoke({"messages": [HumanMessage(content="北京")]})
print(result["messages"][-1].content)
```

### 模型初始化方式

#### 方式1: 直接使用特定类

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="glm-4",
    api_key=os.getenv("ZHIPUAI_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4",
)
```

#### 方式2: 使用统一接口

```python
from langchain.chat_models import init_chat_model

llm = init_chat_model(
    model="glm-4",
    model_provider="openai",
    api_key=os.getenv("ZHIPUAI_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4",
)
```

## 依赖说明

主要依赖包：

- `langchain` - LangChain 核心库
- `langchain-openai` - OpenAI 兼容模型集成
- `langchain-zhipuai` - 智谱AI集成
- `python-dotenv` - 环境变量管理
- `pandas` - 数据处理
- `openpyxl` - Excel 文件处理
- `requests` - HTTP 请求

## API 说明

### 智谱AI

- 官网：https://bigmodel.cn
- 模型：GLM-4
- Base URL：`https://open.bigmodel.cn/api/paas/v4`

### 高德地图天气 API

- 官网：https://lbs.amap.com/
- 接口：`https://restapi.amap.com/v3/weather/weatherInfo`
- 需要申请 API Key

## 学习资源

- [LangChain 官方文档](https://python.langchain.com/)
- [智谱AI 开发文档](https://bigmodel.cn/dev/api)
- [高德地图 API 文档](https://lbs.amap.com/api/)

## 开发计划

- [ ] 添加更多工具示例
- [ ] 实现多轮对话记忆
- [ ] 添加流式输出支持
- [ ] 优化 GUI 界面
- [ ] 添加单元测试
