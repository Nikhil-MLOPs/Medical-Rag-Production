from langchain_core.retrievers import BaseRetriever

def build_retriever(vectorstore, top_k: int):
    return vectorstore.as_retriever(
        search_kwargs={"k": top_k}
    )
