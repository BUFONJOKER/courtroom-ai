from langchain_openai import OpenAIEmbeddings
from config import get_settings

def create_embedding_model() -> OpenAIEmbeddings:
    """
    Create and return an OpenAIEmbeddings instance of model text-embedding-3-small.
    """
    settings = get_settings()  # Use the settings from config.py
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=settings.openai_api_key,
    )

    return embeddings