import os
import sys
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
    ToolMessage
)
from pathlib import Path

# ✅ 修复：正确导入消息类

sys.path.insert(0, str(Path(__file__).parent.parent))
from tools.get_weather import get_weather_fake

# 加载环境变量
load_dotenv()

def main():
    # ---------------------
    # 1. 初始化模型
    # ---------------------
    llm = ChatOpenAI(
        model="glm-4-flash",  # 免费版，效果一样
        temperature=0.3,      # 工具调用建议低温度
        api_key=os.getenv("ZHIPUAI_API_KEY"),
        base_url="https://open.bigmodel.cn/api/paas/v4/",
    )

    # ---------------------
    # 2. 绑定工具
    # ---------------------
    tools = [get_weather_fake]
    tool_map = {tool.name: tool for tool in tools}
    llm_with_tools = llm.bind_tools(tools)

    # ---------------------
    # 3. 构造消息
    # ---------------------
    messages = [
        SystemMessage(content="你是一个专业的天气助手，只回答天气信息"),
        HumanMessage(content="北京")
    ]

    # ---------------------
    # 4. 手动工具调用循环（支持多轮调用）
    # ---------------------
    max_iter = 3  # 最多调用3次工具
    response = None
    for _ in range(max_iter):
        response = llm_with_tools.invoke(messages)
        
        # 如果没有工具调用，结束循环
        if not response.tool_calls:
            break

        # 打印日志
        print(f"\n🤖 模型需要调用工具: {response.tool_calls}")

        # 处理工具调用
        messages.append(response)
        for tool_call in response.tool_calls:
            tool = tool_map[tool_call["name"]]
            result = tool.invoke(tool_call["args"])
            
            # 把工具结果加入消息
            messages.append(ToolMessage(
                content=result,
                tool_call_id=tool_call["id"]
            ))

    # ---------------------
    # 5. 输出最终结果
    # ---------------------
    if response:
        print("\n✅ 最终回答：", response.content)
    else:
        print("\n❌ 模型没有调用工具，无法回答问题")

if __name__ == "__main__":
    print("=" * 60)
    print("手动工具调用 (bind_tools) 优化版")
    print("=" * 60)
    main()