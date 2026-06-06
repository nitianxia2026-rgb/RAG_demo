# chains/rag_chain.py
from operator import itemgetter
from langchain_core.output_parsers import StrOutputParser
from langchain_chroma import Chroma
from langchain_core.embeddings import FakeEmbeddings
from prompts.qa_prompts import rag_prompt
from config import get_llm

def create_rag_chain():
    llm = get_llm()
    output_parser = StrOutputParser()
    
    # 挂载刚才建立好的本地数据库，变成检索器零件
    vectorstore = Chroma(
        persist_directory="vector_store", #查库：从该向量数据库查询
        embedding_function=FakeEmbeddings(size=1536)#带上与Embedding时同样的模型，要将query同样向量化，便于retrieve
    )
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    
    # LCEL 表达式：分流处理 {"question": "..."}
    setup_and_retrieval = {
        "context": itemgetter("question") | retriever, 
        "question": itemgetter("question")
    }
    
    # 组装完整的 RAG 链
    chain = setup_and_retrieval | rag_prompt | llm | output_parser
    return chain