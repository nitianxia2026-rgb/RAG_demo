import warnings
# 告诉 Python：忽略所有 DeprecationWarning 级别的警告
warnings.filterwarnings("ignore", category=DeprecationWarning)
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_core.embeddings import FakeEmbeddings

def build_vector_store():
    print("📂 1. 读取文本...")
    loader = TextLoader("data/university.txt", encoding="utf-8")

    print("✂️ 2. 递归字符切分...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=50, chunk_overlap=10)
    documents = text_splitter.split_documents(loader.load())

    print("💾 3. 写入本地向量库...")
    Chroma.from_documents(
        documents=documents, 
        embedding=FakeEmbeddings(size=1536), 
        persist_directory="vector_store"
    )
    print("✨ 向量数据库构建成功！")