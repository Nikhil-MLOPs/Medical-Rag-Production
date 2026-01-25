import re
from langchain_core.documents import Document

def clean_documents(
    documents: list[Document],
    min_length: int,
) -> list[Document]:
    cleaned: list[Document] = []

    for doc in documents:
        text = doc.page_content
        text = re.sub(r"\s+", " ", text).strip()

        if len(text) < min_length:
            continue

        doc.page_content = text
        cleaned.append(doc)

    return cleaned
