from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

def load_vectorstore(persist_directory: str, embedding_model: str):
    embeddings = HuggingFaceEmbeddings(model_name=embedding_model)

    return Chroma(
        persist_directory=persist_directory,
        embedding_function=embeddings,
    )
