import confident_trace as ct

from rag.retriever import build_retriever_from_folder


QUERIES = [
    "What is the document about?",
    "What charges or legal claims are discussed?",
    "Who are the main parties involved?",
    "What evidence is described, and how is it used?",
    "Summarize the key events by date.",
    
    "What does the file say about Richard B. Crafts?",
    "Find every mention of Connecticut.",
    "Is any detail outside the document assumed by this answer?",
]


def main() -> None:
    ct.init()
    retriever = build_retriever_from_folder("rag/data")

    for query in QUERIES:
        try:
            retriever.invoke(query)
        except Exception as error:
            print(f"{type(error).__name__}: {error}")

    ct.shutdown(timeout_millis=5000)


if __name__ == "__main__":
    main()
