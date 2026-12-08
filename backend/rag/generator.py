from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from model.llm import create_llm

def create_rag_generator(llm):
    """
    Create and return a RAG generator chain using the provided LLM.

    The generator expects a dictionary with these keys when invoked:

    - ``context``: The information the LLM should use to answer the question.
    - ``question``: The user's question.
    """
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a helpful assistant. Answer the user's question using ONLY the provided context. "
            "If the answer is not in the context, say 'I do not have enough information to answer that.'\n\n"
            "Context:\n{context}",
        ),
        ("human", "{question}"),
    ])

    # Create the generator chain
    rag_generator = prompt | llm | StrOutputParser()

    return rag_generator

if __name__ == "__main__":
    # Create the LLM instance
    llm = create_llm()

    # Create the RAG generator
    rag_generator = create_rag_generator(llm)

    # Example usage
    context = "The capital of Bangladesh is Dhaka."
    question = "What is the capital of France?"
    answer = rag_generator.invoke({"context": context, "question": question})
    print(answer)  # Output: The capital of France is Paris.from langchain_core.output_parsers import StrOutputParser
