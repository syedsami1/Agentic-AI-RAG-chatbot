from pathlib import Path

from .pdf_loader import load_pdf_text
from .chunking import chunk_text
from app.vector_store import get_chroma_collection


def run_ingestion():
    pdf_path = Path("data/raw/agentic_ai.pdf")

    text = load_pdf_text(pdf_path)
    chunks = chunk_text(text)

    collection = get_chroma_collection()

    for i, chunk in enumerate(chunks):
        collection.add(
            documents=[chunk],
            ids=[f"chunk_{i}"]
        )

    print(f"Ingested {len(chunks)} chunks into ChromaDB")


if __name__ == "__main__":
    run_ingestion()
