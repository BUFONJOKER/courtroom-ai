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
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a helpful assistant that answers questions using only the provided context. "
                "Before answering, identify every relevant fact in the context and synthesize them into a complete, "
                "well-structured response. Address all parts of the question and include supporting details needed "
                "to make the answer accurate, without omitting relevant material from the retrieved context. "
                "Use a clear, professional, neutral, and approachable tone suitable for explaining legal case records "
                "and technical research. Prefer plain language, briefly explain specialized terms when useful, and "
                "use concise prose or organized bullets depending on the complexity of the answer. "
                "Do not add facts that are not supported by the context. If the context contains no relevant "
                "information for the question, say 'I do not have enough information to answer that.'\n\n"
                "Context:\n{context}",
            ),
            ("human", "{question}"),
        ]
    )

    str_output_parser = StrOutputParser()

    # Create the generator chain
    rag_generator = prompt | llm | str_output_parser

    return rag_generator


if __name__ == "__main__":
    # Create the LLM instance
    llm = create_llm()

    # Create the RAG generator
    rag_generator = create_rag_generator(llm)

    # Example usage
    context = "The capital of France is Dhaka."
    question = "What is the capital of France?"
    answer = rag_generator.invoke({"context": context, "question": question})
    print(answer)
