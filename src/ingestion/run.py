import json
from pathlib import Path
import yaml

from src.ingestion.load_pdf import load_pdfs
from src.processing.filter_pages import filter_pages
from src.processing.clean_text import clean_documents
from src.core.logging_config import setup_logging

import logging

setup_logging()
logger = logging.getLogger(__name__)

CONFIG_PATH = Path("configs/ingestion.yaml")

def run():
    config = yaml.safe_load(CONFIG_PATH.read_text())

    raw_docs = load_pdfs(Path(config["pdf"]["input_dir"]))
    logger.info(f"Loaded {len(raw_docs)} raw documents")

    filtered = filter_pages(
        raw_docs,
        config["filters"]["skip_pages_before"],
        config["filters"]["skip_pages_after"],
    )
    logger.info(f"Filtered to {len(filtered)} documents")

    cleaned = clean_documents(
        filtered,
        config["cleaning"]["min_text_length"],
    )
    logger.info(f"Cleaned to {len(cleaned)} documents")

    output_path = Path(config["pdf"]["output_path"])
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(
            [
                {
                    "page_content": d.page_content,
                    "metadata": d.metadata,
                }
                for d in cleaned
            ],
            f,
            ensure_ascii=False,
            indent=2,
        )

    logger.info(f"Saved cleaned documents to {output_path}")

if __name__ == "__main__":
    run()
