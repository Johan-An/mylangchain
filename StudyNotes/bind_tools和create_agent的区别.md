## 1. 问：在langchain的文档中的“代理”章节看到，在初始化模型后，使用create_agent()创建了一个代理，但是在 base0.py 中没有用到，这也是两种不同的方式吗？

## 答：是的， bind_tools 和 create_agent 是两种不同的工具调用方式！

### 详细对比
| 特性 |bind_tools (您当前的方式) | create_agent (Agent方式)|
| --- | --- | --- |
| 层级 |底层实现 |高层封装 |
| 代码量 |较多 |较少 |
| 控制粒度 |完全控制 |自动处理 |
| 学习曲线 |适合学习 |需要理解概念 |
| 兼容性 |更好 |可能有问题 |

### 工作流程对比(仅为代码示例和说明对比)
方式1: bind_tools (手动方式)
```
# 1. 绑定工具
model_with_tools = llm.bind_tools(tools)

# 2. 调用模型
response = model_with_tools.invoke(messages)

# 3. 检查工具调用
if response.tool_calls:
    # 4. 手动执行工具
    tool_result = tools_map[tool_name].invoke(tool_args)
    
    # 5. 添加到消息历史
    messages.append(response)
    messages.append(ToolMessage(content=tool_result, tool_call_id=tool_id))
    
    # 6. 再次调用模型
    final_response = model_with_tools.invoke(messages)
```

方式2: create_agent (Agent方式)
```
# 1. 创建代理
# 1. 创建 Agent
agent = create_agent(model=llm, tools=tools, system_prompt="...")

# 2. 调用 Agent（自动完成所有步骤）
result = agent.invoke({"input": "北京"})
```