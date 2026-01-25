from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document

def load_pdfs(input_dir: Path) -> list[Document]:
    documents: list[Document] = []

    for pdf_path in input_dir.glob("*.pdf"):
        loader = PyPDFLoader(str(pdf_path))
        docs = loader.load()

        for doc in docs:
            doc.metadata["source"] = pdf_path.name
            documents.append(doc)

    return documents
