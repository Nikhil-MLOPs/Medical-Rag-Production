from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

def test_chunking_produces_chunks():
    docs = [Document(page_content="A" * 1000, metadata={})]
    splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=50)
    chunks = splitter.split_documents(docs)
    assert len(chunks) > 1
