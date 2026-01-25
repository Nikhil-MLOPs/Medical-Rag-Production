import json
from pathlib import Path
from dataclasses_json import config
import yaml

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from src.core.logging_config import setup_logging
import logging

setup_logging()
logger = logging.getLogger(__name__)

EMBED_CONFIG = Path("configs/embeddings.yaml")

def run():
    config = yaml.safe_load(EMBED_CONFIG.read_text())

    chunks = json.loads(Path("data/processed/chunks.json").read_text())
    documents = [
        Document(page_content=c["page_content"], metadata=c["metadata"])
        for c in chunks
    ]

    embeddings = HuggingFaceEmbeddings(
        model_name=config["embeddings"]["model_name"]
    )

    vectorstore = Chroma(
        embedding_function=embeddings,
        persist_directory=config["vectorstore"]["persist_directory"],
    )

    def batch_documents(documents, batch_size):
        for i in range(0, len(documents), batch_size):
            yield documents[i : i + batch_size]


    batch_size = config["embeddings"]["batch_size"]
    total_batches = (len(documents) + batch_size - 1) // batch_size

    for idx, batch in enumerate(batch_documents(documents, batch_size), start=1):
        logger.info(f"Embedding batch {idx}/{total_batches} (size={len(batch)})")
        vectorstore.add_documents(batch)

    logger.info("Embeddings stored successfully")

if __name__ == "__main__":
    run()
