"""
对比两种工具调用方式：
1. 手动工具调用 (bind_tools)
2. 使用 Agent (create_tool_calling_agent)
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
from langchain.agents import create_agent
from tools.get_weather import get_weather_fake, get_weather_real


load_dotenv()


# ============================================
# 使用 Agent (create_agent)
# ============================================
print("=" * 60)
print("使用 Agent (create_agent)")
print("=" * 60)

llm2 = ChatOpenAI(
    model="glm-4",
    temperature=0.7,
    api_key=os.getenv("ZHIPUAI_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4",
)

tools2 = [get_weather_real]

system_prompt = SystemMessage(content="你是一个天气助手")

agent = create_agent(
    model=llm2,
    tools=tools2,
    system_prompt=system_prompt,
)

human_msg = HumanMessage(content="北京")

messages = [human_msg]

result = agent.invoke({
    "messages": messages,
})


final_message = result["messages"][-1]
print(f"\n{final_message.content}") 