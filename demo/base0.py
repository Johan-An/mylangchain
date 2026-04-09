import os
from dotenv import load_dotenv
from tools.get_weather import get_weather_fake, get_weather_real
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage, SystemMessage

load_dotenv()


# ============================================
# 手动工具调用 (bind_tools)
# ============================================
print("=" * 60)
print("手动工具调用 (bind_tools)")
print("=" * 60)

def base0():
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
    
    # print("第一次响应:", response)
    # print("工具调用:", response.tool_calls)

    if response.tool_calls:
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            tool_id = tool_call["id"]
            
            # print(f"\n执行工具: {tool_name}")
            # print(f"参数: {tool_args}")
            
            tool_result = tools_map[tool_name].invoke(tool_args)
            # print(f"工具结果: {tool_result}")
            
            from langchain_core.messages import ToolMessage
            messages.append(response)
            messages.append(ToolMessage(content=tool_result, tool_call_id=tool_id))
        
        final_response = model_with_tools.invoke(messages)
        print("\n最终响应:", final_response.content)
    else:
        print("\n模型直接回复:", response.content)

base0()

