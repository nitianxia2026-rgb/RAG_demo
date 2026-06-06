from langchain_core.prompts import ChatPromptTemplate

# 定义一个用于基础问答的提示词模版，并暴露出去给别人用
base_qa_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个资深的计算机系教授。请用通俗易懂的语言回答大一学生的问题。"),
    ("human", "教授，请问：{question}") # 这里的变量名改成了 question
])

rag_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个严谨的助手。请严格根据<Context>标签中提供的上下文信息来回答问题。如果你在上下文中找不到答案，请直接回答「我不知道」，不要自己胡编乱造。\n\n<Context>\n{context}\n</Context>"),
    ("human", "我的问题是：{question}")
])
