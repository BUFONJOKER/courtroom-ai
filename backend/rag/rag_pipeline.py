from rag.retriever import create_rag_retriever
from rag.format_retriever_chunks import format_docs
from rag.generator import create_rag_generator
from model.llm import create_llm
from model.embedding_model import create_embedding_model


class RAGPipeline:
    """
    A class that encapsulates the RAG (Retrieval-Augmented Generation) pipeline.
    """

    def __init__(self, embedding_model, folder_path: str, llm):
        self.retriever = create_rag_retriever(embedding_model, folder_path)
        self.format_docs = format_docs
        self.generator = create_rag_generator(llm)

    def invoke(self, query: str) -> dict:
        """
        Invokes the RAG pipeline with a given query.
        and returns a dictionary containing the answer, context, and formatted context.
        """

        # Step 1: Retrieve relevant documents
        retrieved_docs = self.retriever.invoke(query)

        # Step 2: Format context for the generator prompt
        formatted_context = self.format_docs(retrieved_docs)

        # Step 3: Generate response based on formatted context
        response = self.generator.invoke(
            {"context": formatted_context, "question": query}
        )

        return {
            "answer": response,
            "context": retrieved_docs,
            "formatted_context": formatted_context,
        }


if __name__ == "__main__":
    folder_path = "rag/data"
    llm = create_llm()
    embedding_model = create_embedding_model()

    rag_pipeline = RAGPipeline(embedding_model, folder_path, llm)

    query = "Define corrective rag?"
    result = rag_pipeline.invoke(query)

    # Extract formatted context and raw documents without re-running retrieval
    formatted_context = result["formatted_context"]
    raw_docs = result["context"]
    answer = result["answer"]

    print(f"Formatted Context:\n{formatted_context}\n")
    print(f"Retrieved Docs Count: {len(raw_docs)}")
    print(f"Response:\n{answer}")
    print(f"Response Type: {type(answer)}")
