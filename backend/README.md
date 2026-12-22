# Courtroom AI Backend

This backend is a retrieval-augmented generation (RAG) prototype for answering questions from a small corpus of legal-case and RAG research PDFs. It retrieves passages from the corpus and asks an OpenAI chat model to answer using only the supplied context. The answer prompt asks for complete, well-structured responses and tells the model to abstain when the context contains no relevant information.

## What the backend does

1. Extracts text from PDFs with `pypdf` and splits it into overlapping chunks.
2. Embeds and indexes chunks in a persistent Chroma vector database.
3. Retrieves the three most similar chunks for a question, retaining source-file and page metadata.
4. Formats the retrieved context and passes it with the question to the answer generator.
5. Evaluates retrieval, generation, and end-to-end application behavior with DeepEval.

The pipeline result includes:

- `answer`: generated response
- `context`: retrieved document chunks
- `formatted_context`: source- and page-labeled context passed to the generator

## Source documents and index

The source PDFs are in `rag/data/`:

- `Case File - State of Connecticut v. Richard B. Crafts.pdf`
- `corrective_rag_paper.pdf`
- `NeurIPS-2020-retrieval-augmented-generation-for-knowledge-intensive-nlp-tasks-Paper.pdf`

The retriever extracts text page by page and splits it into 600-character chunks with 100 characters of overlap. Each chunk records its source path and page number. The persistent Chroma collection is stored in `rag/chroma_db/`; retrieval uses `k=3`.

If the database already exists, the retriever reuses it rather than rebuilding it from the current PDFs. Rebuild the index when the source documents or chunking settings change, so the stored vectors and metadata match the corpus.

## Models and configuration

- Chat model: `gpt-6-luna`, configured in `model/llm.py`.
- Embedding model: `text-embedding-3-small`, configured in `model/embedding_model.py`.
- Configuration: `config.py` loads the required `OPENAI_API_KEY` from `.env`.

## Requirements and setup

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key with access to the configured chat and embedding models

Run commands from the `backend/` directory:

```powershell
uv sync
```

Create `backend/.env`:

```dotenv
OPENAI_API_KEY=your-api-key
```

Keep the key private. Do not commit `.env`.

## Run the RAG pipeline

Run the included example:

```powershell
uv run python -m rag.rag_pipeline
```

Ask a question directly:

```powershell
uv run python -c "from model.embedding_model import create_embedding_model; from model.llm import create_llm; from rag.rag_pipeline import RAGPipeline; app = RAGPipeline(create_embedding_model(), 'rag/data', create_llm()); print(app.invoke('What was the court decision in State v. Crafts?')['answer'])"
```

The pipeline constructor takes the embedding model, PDF folder, and chat model, in that order. `RAGPipeline.invoke(question)` returns the answer together with retrieved and formatted context.

## Evaluation

Evaluation scripts use a `0.70` threshold and `gpt-6-luna` as the GEval judge. Running an evaluation invokes the RAG pipeline and/or judge and embedding models, so it makes API calls.

### Application-level evaluations

The application-level golden set is `eval/application_eval/goldens/correctness/correctness_golden_dataset.json`. It contains five questions drawn from the three PDFs, with `id`, `question`, `ideal_answer`, and `source` fields.

Run each application evaluation from `backend/`:

```powershell
uv run python -m eval.application_eval.evals.correctness_geval
uv run python -m eval.application_eval.evals.completeness_geval
uv run python -m eval.application_eval.evals.style_geval
```

The metrics assess separate qualities:

- **Correctness** checks whether claims are factually wrong or contradict the expected answer; omissions alone should not lower the score.
- **Completeness** checks how many key points in the expected answer are addressed.
- **Style** checks clarity, organization, and tone, targeting a professional, neutral, approachable legal-and-research assistant style.

Application evaluation reports and structured run data are written under `eval/application_eval/results/`. The completeness prompt comparison and case-by-case analysis are in `eval/application_eval/results/completeness_geval/completeness_analysis_20261222.md`.

### RAG component and pipeline evaluations

The RAG-level evaluation scripts are under `eval/rag_eval/evals/`:

- `retriever_eval.py`: contextual precision and contextual recall
- `generator_eval.py`: faithfulness and answer relevancy
- `rag_pipeline_eval.py`: contextual relevancy, faithfulness, and answer relevancy

Historical reports and structured results are under `eval/rag_eval/results/`. These runs use different golden sets and configurations, so compare scores only when the metric, dataset, model, and retrieval settings match. Some older scripts retain output paths configured as `rag_eval/results/`; check the configured output path before running them.

### Saved evaluation snapshot

These are saved results, not guarantees of future performance:

| Evaluation | Latest recorded result | Notes |
|---|---|---|
| Application correctness | Average `0.74`; 3/5 passed | Two cases failed due to inaccurate claims about missing context. |
| Application completeness | Average `0.54`; 3/5 passed | The prompt update improved pass rate from 2/5 to 3/5; broad questions still expose retrieval gaps. |
| Application style | Average `0.90`; 5/5 passed | Answers were rated clear, professional, neutral, and well organized. |
| RAG pipeline (Dec. 17 run) | Contextual relevancy average `0.474`; 2/5 passed. Faithfulness and answer relevancy were `1.000` | The report used `k=3`, 600-character chunks, and 100-character overlap. |
| Retriever (15-case saved run) | Precision `0.954`; recall `0.914`; 14/15 passed each metric | This used a different golden set and configuration from the pipeline evaluation. |
| Generator (Dec. 9 saved runs) | Faithfulness average `0.362` on 3 cases; all 3 failed | A later 15-case run timed out on 12 cases, so its score covers only the 3 completed cases. |

The completeness evaluation showed that a stronger generation prompt can improve answers when the retrieved context contains the needed evidence, but it cannot compensate for relevant chunks that retrieval misses. Broad questions about evidence spread across a document are especially sensitive to retrieval coverage.

## Project layout

```text
backend/
├── config.py
├── model/
│   ├── embedding_model.py
│   └── llm.py
├── rag/
│   ├── data/                 # Source PDFs
│   ├── chroma_db/            # Persistent vector index
│   ├── format_retriever_chunks.py
│   ├── generator.py          # Context-grounded answer prompt
│   ├── rag_pipeline.py       # Retrieval and generation together
│   └── retriever.py          # PDF loading, chunking, and retrieval
└── eval/
    ├── application_eval/
    │   ├── evals/            # Correctness, completeness, and style GEval
    │   ├── goldens/          # Five-question application golden set
    │   └── results/          # Reports and structured evaluation runs
    └── rag_eval/
        ├── evals/            # Retriever, generator, and pipeline evaluations
        ├── goldens/
        └── results/
```

`main.py` remains a placeholder; use `python -m rag.rag_pipeline` to run the included RAG example.
