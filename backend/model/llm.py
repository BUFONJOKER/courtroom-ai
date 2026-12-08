import os
from langchain_openai import ChatOpenAI
from config import get_settings

def create_llm() -> ChatOpenAI:
    """
    Create and return a ChatOpenAI instance using the model specified in the settings.
    """
    settings = get_settings()  # Use the settings from config.py

    return ChatOpenAI(model="gpt-5-nano", temperature=0, api_key=settings.openai_api_key)

