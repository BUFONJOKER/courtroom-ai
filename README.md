# Courtroom AI

Courtroom AI is an AI-powered virtual courtroom simulation designed to recreate a real court hearing. A case brings together an accused person, prosecutor, defense attorney, judge, and witnesses to take part in the proceedings.

## Project status

- **Backend:** In progress. The current work is a retrieval-augmented generation (RAG) prototype that retrieves passages from PDF documents and uses an OpenAI model to answer questions from them.
- **Frontend:** Not started yet.

The backend currently uses PDFs about the State of Connecticut v. Richard B. Crafts case and RAG research. It splits the documents into chunks, stores embeddings in Chroma, retrieves relevant passages, and generates answers grounded in the retrieved context.

## Technology

- Python 3.11+
- LangChain
- OpenAI chat and embedding models
- Chroma vector database
- DeepEval for RAG evaluation

## Repository structure

```text
courtroom-ai/
├── backend/   # RAG pipeline, PDF corpus, and evaluation
├── doc/       # Project prompts and supporting documents
└── README.md # Project overview
```

For backend setup, usage, and evaluation instructions, see the [backend README](backend/README.md).

## Planned work

1. Continue developing and evaluating the backend.
2. Start frontend development.
3. Connect the frontend to the backend and build the complete virtual courtroom experience.
