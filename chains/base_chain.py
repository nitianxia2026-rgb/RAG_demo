# chains/base_chain.py
from langchain_core.output_parsers import StrOutputParser
# 🚀 关键：从我们刚刚写的 prompts 文件夹里，把模版零件导入进来
from prompts.qa_prompts import base_qa_prompt
# 从 config 里把初始化模型的函数拿过来（假设 config.py 里有 get_llm）
from config import get_llm

def create_base_chain():
    # 1. 拿到大模型实例
    llm = get_llm()

    # 2. 拿到脱水解析器
    output_parser = StrOutputParser()

    # 3. 组装流水线！
    # 这里的数据流：外部输入的字典 -> base_qa_prompt -> llm -> output_parser
    chain = base_qa_prompt | llm | output_parser

    # 4. 把这条组装好的成品流水线返回出去
    return chain
