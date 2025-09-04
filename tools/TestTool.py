from datetime import datetime
from typing import List, Dict, Any, Optional
from qwen3_agent_function_calling.tools.Tool import Tool

class TestTool(Tool):
    """时间查询工具"""

    def get_name(self) -> str:
        return "test"

    def get_description(self) -> str:
        return "用户测试工具调用"

    def execute(self, arguments: Dict[str, Any]) -> str:
        printout = "TestTool已经被调用"
        return printout
