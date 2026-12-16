from langchain_openai import ChatOpenAI
from config import get_settings
from langchain_core.output_parsers import StrOutputParser
from typing import Literal

# from langchain_ollama import ChatOllama


def create_llm() -> ChatOpenAI:
    """
    Create and return a ChatOpenAI instance of model gpt-6-luna".
    """
    settings = get_settings()  # Use the settings from config.py

    llm = ChatOpenAI(
        model="gpt-6-luna",
        reasoning_effort="none",  # Optional: disables reasoning tokens for lower cost & faster RAG responses
        api_key=settings.openai_api_key.get_secret_value(),
    )

    return llm
    # return ChatOpenAI(
    #     model="gpt-6-luna", temperature=0, api_key=settings.openai_api_key
    # )


# if __name__ == "__main__":
#     llm = create_llm()
#     query = "Hello, how are you?"

#     chain = llm | StrOutputParser()
#     result = chain.invoke(query)
#     print(f"LLM created: {llm}")
#     print(f"Result: {result}")
