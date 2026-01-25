from langchain_core.prompts import ChatPromptTemplate

RAG_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a medical assistant. "
            "Answer ONLY using the provided context. "
            "Cite page numbers in your answer."
            "Cite the source from which your answer is derived."
        ),
        ("human", "{question}"),
        ("human", "Context:\n{context}")
    ]
)
