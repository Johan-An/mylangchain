"""
对比两种初始化模型的方式
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ============================================
# 方式1: 直接使用特定类（您当前的方式）
# ============================================
print("=" * 50)
print("方式1: 直接使用 ChatOpenAI")
print("=" * 50)

from langchain_openai import ChatOpenAI

llm_direct = ChatOpenAI(
    model="glm-4",
    temperature=0.7,
    api_key=os.getenv("ZHIPUAI_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4",
)

response1 = llm_direct.invoke("你好")
print(f"响应: {response1.content}\n")


# ============================================
# 方式2: 使用 init_chat_model() 统一接口
# ============================================
print("=" * 50)
print("方式2: 使用 init_chat_model()")
print("=" * 50)

from langchain.chat_models import init_chat_model

llm_unified = init_chat_model(
    model="glm-4",
    model_provider="openai",
    temperature=0.7,
    api_key=os.getenv("ZHIPUAI_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4",
)

response2 = llm_unified.invoke("你好")
print(f"响应: {response2.content}\n")


# ============================================
# 方式3: 自动推断提供商（更简洁）
# ============================================
print("=" * 50)
print("方式3: 自动推断提供商")
print("=" * 50)

llm_auto = init_chat_model(
    model="gpt-4o-mini",
    temperature=0.7,
)

response3 = llm_auto.invoke("你好")
print(f"响应: {response3.content}\n")


# ============================================
# 总结
# ============================================
print("=" * 50)
print("总结对比")
print("=" * 50)
print("""
init_chat_model() 的优势：

1. 统一接口 - 不需要记住不同提供商的类名
   - OpenAI → ChatOpenAI
   - Anthropic → ChatAnthropic
   - 智谱AI → ChatOpenAI (兼容模式)
   
2. 自动推断 - 根据模型名称自动选择提供商
   - "gpt-4o" → 自动使用 OpenAI
   - "claude-3" → 自动使用 Anthropic
   - "glm-4" → 需要指定 model_provider="openai"
   
3. 易于切换 - 只需改参数，不需要改导入
   - 从 OpenAI 切换到智谱AI，只需改 base_url

您当前使用 ChatOpenAI 的方式完全正确！
init_chat_model() 只是提供了更统一的接口，两种方式功能相同。
""")
