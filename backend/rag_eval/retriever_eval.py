from rag.retriever import build_retriever_from_folder

if __name__ == "__main__":
    retriever = build_retriever_from_folder("rag/data")
    query = "what is the document about?"
    results = retriever.invoke(query)

    print("Retriever built successfully.")
    print(f"Query: {query}")
    print(f"Results: {results}")