from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from config import settings


# Load all the pdfs in the data folder
def load_pdfs_from_folder(folder_path):
    pdf_files = []
    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            pdf_files.append(os.path.join(folder_path, file))
    return pdf_files


def load_and_split_pdfs(pdf_files):

    all_texts = []
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)

    for pdf_file in pdf_files:

        reader = PdfReader(pdf_file)
        documents = []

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
        all_texts.extend(texts)

    return all_texts


def create_retriever_from_texts(
    all_texts, persist_directory="rag/chroma_db", collection_name="courtroom_ai"
):

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=settings.openai_api_key.get_secret_value(),
    )

    vectorstore = Chroma.from_documents(
        documents=all_texts,
        embedding=embeddings,
        persist_directory=persist_directory,
        collection_name=collection_name,
    )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    return retriever


# write code to use embeddings if the vectorstore already exists, else create a new one
def get_retriever(
    all_texts, persist_directory="rag/chroma_db", collection_name="courtroom_ai"
):
    try:
        # Try to load the existing vectorstore
        embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small",
            api_key=settings.openai_api_key.get_secret_value(),
        )
        vectorstore = Chroma(
            persist_directory=persist_directory,
            collection_name=collection_name,
            embedding=embeddings,
        )
        return vectorstore.as_retriever(search_kwargs={"k": 4})
    except Exception as e:
        # If it doesn't exist, create a new one
        return create_retriever_from_texts(
            all_texts, persist_directory, collection_name
        )


if __name__ == "__main__":
    folder_path = "rag/data"
    pdf_files = load_pdfs_from_folder(folder_path)
    all_texts = load_and_split_pdfs(pdf_files)
    retriever = get_retriever(all_texts)

    # Test the retriever
    query = "What is the document about?"
    docs = retriever.invoke(query)

    print(f"Query: {query}")
    for i, doc in enumerate(docs):
        print(f"\nDocument {i + 1}:")
        print(f"Source: {doc.metadata['source']}, Page: {doc.metadata['page']}")
        print(f"Content: {doc.page_content[:500]}...")  # Print first 500 characters
