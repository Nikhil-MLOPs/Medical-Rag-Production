import yaml
from pathlib import Path

from src.retrieval.vectorstore import load_vectorstore
from src.retrieval.retriever import build_retriever
from src.retrieval.cache import SimpleCache
from src.chains.rag_chain import build_rag_chain
from src.chains.memory import build_memory

def run_query(question: str):
    retrieval_cfg = yaml.safe_load(Path("configs/retrieval.yaml").read_text())
    embed_cfg = yaml.safe_load(Path("configs/embeddings.yaml").read_text())
    llm_cfg = yaml.safe_load(Path("configs/llm.yaml").read_text())

    cache = SimpleCache(retrieval_cfg["cache"]["ttl_seconds"])

    cached = cache.get(question)
    if cached:
        return cached

    vectorstore = load_vectorstore(
        persist_directory=embed_cfg["vectorstore"]["persist_directory"],
        embedding_model=embed_cfg["embeddings"]["model_name"],
    )

    retriever = build_retriever(
        vectorstore,
        retrieval_cfg["retriever"]["top_k"],
    )

    chain = build_rag_chain(retriever, llm_cfg["llm"])
    memory = build_memory(retrieval_cfg["memory"]["max_turns"])

    response = chain.invoke(question)

    cache.set(question, response)
    return response
