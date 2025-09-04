基于通义千问官方文档开发的function calling工具。
https://help.aliyun.com/zh/model-studio/qwen-function-calling?spm=a2c4g.11186623.help-menu-2400256.d_0_7_1.55075177pUUMLY&scm=20140722.H_2862208._.OR_help-T_cn~zh-V_1

环境准备：
ollama部署qwen:4b

一、各类介绍：
1. IntelligentAgent -- 协调各组件工作
2. ToolManager -- 工具管理器，负责管理和执行所有工具
3. OpenAIClient -- OpenAI兼容客户端封装
4. ConversationManager -- 对话管理器，负责维护对话历史和构建上下文
5. tools/Tool -- 工具基类，所有工具都应继承此类
6. tools/CalculatorTool -- 计算器工具
7. tools/WeatherTool -- 天气查询工具
8. tools/DateTimeTool -- 时间查询工具
9. tools/TestTool -- 用于说明新添加工具步骤的测试工具


二、类关系调用拓扑简图：
                                              |--> Tool
                                              |--> CalculatorTool
                           |--> ToolManager --|--> WeatherTool
                           |                  |--> DateTimeTool
                           |                  |--> TestTool
main -> IntelligentAgent --|--> OpenAIClient
                           |
                           |--> ConversationManager


三、启用入口：
main.py, 运行即可。
可以在这个里添加http服务构建微服务。

四、说明
程序中提到的三个工具是测试用例，请修改它们接入您需要调用的方法。

五、添加工具并调用（如果需要删掉某个测试方法，按照此处提到的相关地方删掉或只做功能进一步调整即可）
1. 按照CalculatorTool.py、WeatherTool.py、DateTimeTool.py的格式编写您的工具类，比如TestTool.py，放在tools文件夹下。
    如：在里面定义其工具方法名为 test
        def get_name(self) -> str:
            return "test"
2. 在ToolManager.py里的_register_default_tools方法下注册您的工具比如TestTool.py。
    如：default_tools = [
            CalculatorTool(),
            WeatherTool(),
            DatetimeTool(),
            CustomerTool()
        ]
3. 在ConversationManager.py里的_get_system_message方法下的return字符里面添加形如已经列出的1、2、3三个tool的调用提示词的描述。
    如：添加4如下
        1. 数学计算问题 → 调用 calculator 工具，参数为数学表达式（如"2+3*4"）
        2. 天气查询问题 → 调用 weather 工具，参数为城市名称（如"北京"）
        3. 时间查询问题 → 调用 get_datetime 工具，无需参数
        4. 用户测试工具调用 -> 调用 test 工具，无需参数  （test是前面#1中所述的定义在CustomerTool.py里的工具名）
        5 其他问题 → 直接回答，不调用工具
4. 运行main.py，在系统出现 “你：”时输入“测试工具”，此时就会调用您自己定义的工具的方法了。


六、运行结果示例。（其中 “你：”后面的均为用户输入，“助手：”后面的为模型回答）
C:\Users\ZKJS\miniconda3\envs\agentyuan\python.exe D:\LLM\agent\agent_function_calling\main.py
已注册工具: calculator
已注册工具: weather
已注册工具: get_datetime
已注册工具: test
智能助手已启动（输入 'exit' 退出，'clear' 清空历史）
支持功能：数学计算、天气查询、时间查询
示例：'3加5乘2等于多少？'、'北京天气怎么样？'、'现在几点了？'

你：测试工具
助手：<think>
好的，用户发来的是“测试工具”，我需要根据之前的指示来处理。首先，用户的问题属于其他问题，因为没有涉及到数学计算、天气查询或时间查询。根据规则，其他问题应该直接回答，不调用工具。不过，查看提供的工具列表，有一个test函数，但它的描述是用户测试工具调用，可能用于测试目的。但根据规则，其他问题不需要调用工具，所以应该直接回复。不过可能用户是想测试工具调用是否正确，所以可能需要调用test函数。但根据指示，其他问题直接回答，所以应该回复“您提到的测试工具，我已记录，请随时告知需要执行的操作。”这样既符合规则，又保持友好。
</think>

您提到的测试工具，我已记录，请随时告知需要执行的操作。

你：用户测试工具调用
助手：TestTool已经被调用

你：测试工具
助手：TestTool已经被调用

你：
助手：再见！

Process finished with exit code 0




