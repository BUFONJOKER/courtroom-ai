from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
# from dotenv import load_dotenv
from config import get_settings


# Load all the pdfs in the data folder
def load_pdfs_from_folder(folder_path: str) -> list[str]:
    """
    Load all the PDF files from the specified folder and return their paths.
    """
    pdf_files: list[str] = []
    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            pdf_files.append(os.path.join(folder_path, file))
    return pdf_files



def load_and_split_pdfs(pdf_files: list[str]) -> list[Document]:
    """
    Load and split the provided PDF files into chunks of text.
    """
    chunks: list[Document] = []
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)

    for pdf_file in pdf_files:

        reader = PdfReader(pdf_file)
        documents: list[Document] = []

        for page_num, page in enumerate(reader.pages):
            text = page.extract_text() or ""
            if text.strip():  # Only add non-empty text
                documents.append(
                    Document(
                        page_content=text,
                        metadata={"source": pdf_file, "page": page_num + 1},
                    )
                )

        texts = text_splitter.split_documents(documents)
        chunks.extend(texts)

    return chunks


def create_retriever_from_texts(
    chunks : list[Document], persist_directory : str ="rag/chroma_db", collection_name : str ="courtroom_ai"
):
    """
    Create a retriever from the provided chunks and persist it to the specified directory.
    """
    settings = get_settings()  # Use the settings from config.py
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=settings.openai_api_key,
    )
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_directory,
        collection_name=collection_name,
    )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    return retriever


# write code to use embeddings if the vectorstore already exists, else create a new one
def get_retriever(
    chunks : list[Document], persist_directory : str ="rag/chroma_db", collection_name : str ="courtroom_ai"
):
    """
    Get a retriever from the vectorstore if it exists, else create a new one from the provided chunks.
    """
    # Check if the vectorstore already exists
    if os.path.exists(persist_directory) and os.listdir(persist_directory):
        settings = get_settings()
        embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small",
            api_key=settings.openai_api_key,
        )
        vectorstore = Chroma(
            persist_directory=persist_directory,
            embedding_function=embeddings,
            collection_name=collection_name,
        )
    else:
        vectorstore = create_retriever_from_texts(
            chunks, persist_directory=persist_directory, collection_name=collection_name
        )


    return vectorstore.as_retriever(search_kwargs={"k": 4})

def build_retriever_from_folder(folder_path: str = "rag/data"):
    """
    Build a retriever from the PDF files in the specified folder.
    """
    pdf_files = load_pdfs_from_folder(folder_path)
    chunks = load_and_split_pdfs(pdf_files)
    retriever = get_retriever(chunks)
    return retriever

if __name__ == "__main__":
    folder_path = "rag/data"
    pdf_files = load_pdfs_from_folder(folder_path)
    chunks = load_and_split_pdfs(pdf_files)
    # print(f"Loaded and split {len(chunks)} chunks from {len(pdf_files)} PDF files.")
    retriever = get_retriever(chunks)

    # Test the retriever
    query = "What is the document about?"
    docs = retriever.invoke(query)

    print(f"Query: {query}")
    for i, doc in enumerate(docs):
        print(f"\nDocument {i + 1}:")
        print(f"Source: {doc.metadata['source']}, Page: {doc.metadata['page']}")
        print(f"Content: {doc.page_content[:500]}...")  # Print first 500 characters
