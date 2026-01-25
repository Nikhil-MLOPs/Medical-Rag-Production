from langchain_core.documents import Document

def filter_pages(
    documents: list[Document],
    skip_before: int,
    skip_after: int,
) -> list[Document]:
    filtered: list[Document] = []

    for doc in documents:
        page_num = doc.metadata.get("page", 0)

        if page_num < skip_before:
            continue
        if page_num > skip_after:
            continue

        filtered.append(doc)

    return filtered
