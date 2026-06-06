from langchain_openai import ChatOpenAI
import os
def get_llm():
    return ChatOpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url="https://api.deepseek.com",
        model="deepseek-v4-flash",
        )



