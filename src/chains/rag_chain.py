from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from src.chains.prompts import RAG_PROMPT

def build_rag_chain(retriever, llm_config):
    llm = ChatOllama(
        model=llm_config["model"],
        temperature=llm_config["temperature"],
        streaming=llm_config["streaming"],
    )

    chain = (
        {
            "context": retriever,
            "question": RunnablePassthrough(),
        }
        | RAG_PROMPT
        | llm
        | StrOutputParser()
    )

    return chain
