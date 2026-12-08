from langchain_openai import ChatOpenAI
from config import get_settings

def create_llm():
    """
    Create a ChatOpenAI instance using model gpt-5-nano.
    """
    settings = get_settings()  # Use the settings from config.py
    llm = ChatOpenAI(
        model="gpt-5-nano",
        temperature=0,
        api_key=settings.openai_api_key,
    )
    return llm