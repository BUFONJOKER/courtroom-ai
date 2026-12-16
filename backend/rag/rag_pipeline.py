from rag.generator import create_rag_generator
from rag.retriever import create_rag_retriever
from model.llm import create_llm

class RAGPipeline:
    def __init__(self, folder_path:str, llm):
        self.retriever = create_rag_retriever(folder_path)
        self.generator = create_rag_generator(llm)

    def invoke(self, query):
        # Step 1: Retrieve relevant documents
        retrieved_docs = self.retriever.invoke(query)

        # Step 2: Generate response based on retrieved documents
        response = self.generator.invoke({"context": retrieved_docs, "question": query})

        return response

if __name__ == "__main__":

    folder_path = "rag/data"
    llm = create_llm()

    rag_pipeline = RAGPipeline(folder_path, llm)

    # Example query
    query = "Define corrective rag?"
    response = rag_pipeline.invoke(query)
    print(f"Response: {response}")