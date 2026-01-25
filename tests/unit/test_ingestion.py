from langchain_core.documents import Document
from src.processing.filter_pages import filter_pages
from src.processing.clean_text import clean_documents

def test_filter_pages():
    docs = [
        Document(page_content="A", metadata={"page": 10}),
        Document(page_content="B", metadata={"page": 50}),
        Document(page_content="C", metadata={"page": 5000}),
    ]

    filtered = filter_pages(docs, skip_before=30, skip_after=4066)
    assert len(filtered) == 1
    assert filtered[0].page_content == "B"

def test_clean_documents():
    docs = [
        Document(page_content="  short  ", metadata={}),
        Document(page_content="This is a valid medical sentence.", metadata={}),
    ]

    cleaned = clean_documents(docs, min_length=10)
    assert len(cleaned) == 1
