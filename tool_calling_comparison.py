"""
LangChain 工具调用的两种方式对比
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

load_dotenv()


@tool
def get_weather_fake(city: str) -> str:
    """获取城市的天气信息（模拟）"""
    return f"{city}的天气: 晴朗, 温度: 25℃, 湿度: 60%"


# ============================================
# 方式1: 手动工具调用 (bind_tools)
# ============================================
print("=" * 60)
print("方式1: 手动工具调用 (bind_tools)")
print("=" * 60)

llm = ChatOpenAI(
    model="glm-4",
    temperature=0.7,
    api_key=os.getenv("ZHIPUAI_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4",
)

tools = [get_weather_fake]
tools_map = {tool.name: tool for tool in tools}
model_with_tools = llm.bind_tools(tools)

system_msg = SystemMessage(content="你是一个天气助手")
human_msg = HumanMessage(content="北京")
messages = [system_msg, human_msg]

response = model_with_tools.invoke(messages)

if response.tool_calls:
    for tool_call in response.tool_calls:
        tool_name = tool_call["name"]
        tool_args = tool_call["args"]
        tool_id = tool_call["id"]
        
        tool_result = tools_map[tool_name].invoke(tool_args)
        
        messages.append(response)
        messages.append(ToolMessage(content=tool_result, tool_call_id=tool_id))
    
    final_response = model_with_tools.invoke(messages)
    print(f"响应: {final_response.content}\n")


# ============================================
# 总结对比
# ============================================
print("=" * 60)
print("两种工具调用方式的区别")
print("=" * 60)
print("""
您当前使用的是方式1：bind_tools (手动工具调用)

方式1: bind_tools (手动方式)
--------------------------------------
优点：
- 底层实现，理解工作原理
- 完全控制工具调用流程
- 适合学习和调试
- 兼容性好（支持智谱AI等）

缺点：
- 代码量大
- 需要手动管理消息历史
- 需要手动执行工具

代码流程：
1. 绑定工具到模型 (bind_tools)
2. 调用模型获取响应
3. 检查是否有工具调用 (tool_calls)
4. 手动执行工具
5. 将工具结果添加到消息历史
6. 再次调用模型获取最终响应


方式2: create_agent (Agent方式)
--------------------------------------
优点：
- 高层封装，代码简洁
- 自动处理工具调用流程
- 自动管理消息历史
- 适合生产环境

缺点：
- 需要理解 Agent 概念
- 可能与某些模型不兼容（如智谱AI）
- 控制粒度较粗

代码流程：
1. 创建 Agent (create_agent)
2. 调用 Agent 执行任务
3. Agent 自动完成所有步骤


推荐：
- 学习阶段：使用 bind_tools，理解底层原理
- 生产环境：使用 create_agent，提高开发效率
- 兼容性问题：使用 bind_tools，兼容性更好

您当前的 bind_tools 方式完全正确！
这是理解 Agent 工作原理的最佳方式。
""")
