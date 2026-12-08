import json
from pathlib import Path

from langchain_chroma import Chroma


RAG_DIRECTORY = Path(__file__).resolve().parent
PERSIST_DIRECTORY = RAG_DIRECTORY / "chroma_db"
COLLECTION_NAME = "courtroom_ai"
OUTPUT_PATH = RAG_DIRECTORY / "chunks.json"


def export_chunks() -> int:
    """Export all stored document chunks and metadata from Chroma to JSON."""
    if not PERSIST_DIRECTORY.is_dir():
        raise FileNotFoundError(f"Chroma database not found: {PERSIST_DIRECTORY}")

    vectorstore = Chroma(
        persist_directory=str(PERSIST_DIRECTORY),
        collection_name=COLLECTION_NAME,
    )
    stored_chunks = vectorstore.get(include=["documents", "metadatas"])
    ids = stored_chunks["ids"]
    documents = stored_chunks["documents"]
    metadatas = stored_chunks["metadatas"]

    if not ids:
        raise RuntimeError(
            f"No chunks found in the '{COLLECTION_NAME}' collection at "
            f"{PERSIST_DIRECTORY}"
        )

    chunks = [
        {
            "id": chunk_id,
            "content": content,
            "metadata": metadata or {},
        }
        for chunk_id, content, metadata in zip(
            ids, documents, metadatas, strict=True
        )
    ]

    OUTPUT_PATH.write_text(
        json.dumps(chunks, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Exported {len(chunks)} chunks to {OUTPUT_PATH}")
    return len(chunks)


if __name__ == "__main__":
    export_chunks()
