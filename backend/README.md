# Courtroom AI Backend

This backend is a retrieval-augmented generation (RAG) prototype for asking questions about a small collection of legal and RAG research documents. It finds relevant passages, then uses an OpenAI language model to answer from those passages. If the context does not contain an answer, the generator is instructed to say that it does not have enough information.

## What it includes

- PDF loading and text splitting into overlapping chunks.
- OpenAI embeddings stored in a persistent Chroma vector database.
- Retrieval of the four most relevant chunks, including source and page metadata.
- A context-only answer generator built with LangChain.
- DeepEval scripts and golden datasets for evaluating retrieval and generation.

## Documents

The source PDFs are in `rag/data/`:

- `Case File - State of Connecticut v. Richard B. Crafts.pdf`
- `NeurIPS-2020-retrieval-augmented-generation-for-knowledge-intensive-nlp-tasks-Paper.pdf`
- `corrective_rag_paper.pdf`

The local Chroma database is stored in `rag/chroma_db/`. If it does not exist, the first run creates it from the PDFs. Later runs reuse the stored vector database.

## Requirements

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key with access to the configured models

## Setup

Run these commands from the `backend` directory:

```powershell
uv sync
```

Create a `.env` file in `backend/` and add your API key:

```dotenv
OPENAI_API_KEY=your-api-key
```

Keep the key private. The application reads `.env`; `.env` is ignored by Git.

## Run a question

From `backend/`, run the included example:

```powershell
uv run python -m rag.rag_pipeline
```

To ask a different question, use the pipeline directly:

```powershell
uv run python -c "from model.llm import create_llm; from rag.rag_pipeline import RAGPipeline; result = RAGPipeline('rag/data', create_llm()).invoke('What was the court decision in State v. Crafts?'); print(result['answer'])"
```

The pipeline result includes the generated `answer`, the retrieved document `context`, and the `formatted_context` sent to the model. The chat model is configured in `model/llm.py`; embeddings use `text-embedding-3-small` from `model/embedding_model.py`.

## Evaluate

Run the retriever or generator evaluation from `backend/`:

```powershell
uv run python -m rag_eval.retriever_eval
uv run python -m rag_eval.generator_eval
```

Both evaluations make model/API calls and use DeepEval metrics. Results are saved under `rag_eval/results/`; the golden datasets are under `rag_eval/goldens/`. The saved retriever runs show strong contextual precision and recall. The saved generator evaluations are below the configured faithfulness threshold, so generator quality still needs improvement.

## Project layout

```text
backend/
├── config.py                 # Loads OpenAI settings from .env
├── model/                    # Chat model and embedding setup
├── rag/
│   ├── data/                 # Source PDFs
│   ├── chroma_db/            # Persistent vector database
│   ├── retriever.py          # PDF loading, chunking, and retrieval
│   ├── generator.py          # Context-grounded answer generation
│   └── rag_pipeline.py       # Retrieval and generation together
└── rag_eval/
    ├── goldens/              # Evaluation datasets
    └── results/              # Saved evaluation results
```

`main.py` is currently a placeholder; use `python -m rag.rag_pipeline` to run the RAG example.
