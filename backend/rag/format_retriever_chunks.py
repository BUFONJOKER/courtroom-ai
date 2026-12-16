from rag.retriever import create_rag_retriever


def format_docs(docs) -> str:
    '''
    Formats a list of documents into a single string with a specific format.
    Each document is represented with its source, page, and content.
    '''

    formatted = []
    for i, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source", "unknown")
        page = doc.metadata.get("page", "N/A")
        # Clean up excessive internal newlines if needed
        content = " ".join(doc.page_content.split())
        formatted.append(f"[Source {i} | file: {source} | page: {page}]\n{content}")
    return "\n\n---\n\n".join(formatted)


if __name__ == "__main__":
    folder_path = "rag/data"
    retriever = create_rag_retriever(folder_path)

    # Example query
    query = "Define corrective rag?"
    docs = retriever.invoke(query)

    formatted_docs = format_docs(docs)
    print(f"Formatted Documents:\n{formatted_docs}")
