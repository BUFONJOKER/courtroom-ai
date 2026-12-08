import os
from langchain_openai import ChatOpenAI
from config import get_settings

def create_llm() -> ChatOpenAI:
    """
    Create and return a ChatOpenAI instance of model gpt-5-nano.
    """
    settings = get_settings()  # Use the settings from config.py

    return ChatOpenAI(model="gpt-5-nano", temperature=0, api_key=settings.openai_api_key)
