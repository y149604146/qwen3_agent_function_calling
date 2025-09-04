from qwen3_agent_function_calling.IntelligentAgent import IntelligentAgent

if __name__ == "__main__":
    # 启动智能代理
    agent = IntelligentAgent(model="qwen3:4b")
    agent.run_interactive()