# main.py
import sys
from dotenv import load_dotenv
# 导入三条不同流水线的入口函数
from build_store import build_vector_store
from chains.rag_chain import create_rag_chain
from chains.base_chain import create_base_chain

load_dotenv()

if __name__ == "__main__":
    # 获取命令行参数，例如：python3 main.py --build
    args = sys.argv[1:]

    if "--build" in args:
        # ---------------- 离线建库模式 ----------------
        print("🛠️ 收到指令：开始构建/更新本地向量数据库...")
        build_vector_store()
        print("✨ 向量数据库落盘成功，请检查 vector_store/ 文件夹。")

    elif "--rag" in args:
        # ---------------- 在线问答模式 (RAG) ----------------
        print("🚀 正在初始化 RAG 检索增强问答系统...")
        my_rag_chain = create_rag_chain()

        print("🤖 机器初始化完毕。")
        user_question = input("请输入问题： ")

        print(f"\n🙋‍♂️ 我的问题：{user_question}")
        result = my_rag_chain.invoke({"question": user_question})

        print("--- 大模型回复 ---")
        print(result)

    else:
        # ---------------- 自然对话模式 (默认) ----------------
        print("💬 自然对话模式（基于 base_chain）")
        print("输入 exit 或 quit 退出\n")

        while True:
            user_input = input("🙋‍♂️ 你：")
            if user_input.lower() in ["exit", "quit", "q"]:
                print("👋 再见！")
                break

            chain = create_base_chain()
            response = chain.invoke({"question": user_input})
            print(f"🤖 教授：{response}\n")
