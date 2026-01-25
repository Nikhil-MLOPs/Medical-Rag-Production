import json
from pathlib import Path
import yaml

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.core.logging_config import setup_logging
import logging

setup_logging()
logger = logging.getLogger(__name__)

CHUNK_CONFIG = Path("configs/chunking.yaml")

def run():
    config = yaml.safe_load(CHUNK_CONFIG.read_text())

    docs = json.loads(Path(config["documents"]["input_path"]).read_text(encoding="utf-8"))

    documents = [
        Document(page_content=d["page_content"], metadata=d["metadata"])
        for d in docs
    ]

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=config["chunking"]["chunk_size"],
        chunk_overlap=config["chunking"]["chunk_overlap"],
    )

    chunks = splitter.split_documents(documents)
    logger.info(f"Generated {len(chunks)} chunks")

    output_path = Path(config["documents"]["output_path"])
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(
            [
                {"page_content": c.page_content, "metadata": c.metadata}
                for c in chunks
            ],
            f,
            indent=2,
        )

if __name__ == "__main__":
    run()
