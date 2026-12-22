# eval_rag_pipeline.py
import json
from typing import List
from deepeval import evaluate
from deepeval.evaluate import DisplayConfig
from deepeval.metrics import (
    AnswerRelevancyMetric,
    ContextualRelevancyMetric,
    FaithfulnessMetric,
)
from deepeval.test_case import LLMTestCase

from model.embedding_model import create_embedding_model
from model.llm import create_llm
from rag.rag_pipeline import RAGPipeline

GOLDEN_PATH = "eval/rag_eval/goldens/generator/generator_golden_dataset.json"
THRESHOLD = 0.7
JUDGE_MODEL = "gpt-6-luna"  # Use OpenAI's GPT-6 Luna for evaluation




def run(rag):
    # settings = get_settings()
    # active_provider = judge_provider or settings.judge_provider

    # 1. LOAD queries
    with open(GOLDEN_PATH, encoding="utf-8") as f:
        golden_dataset = json.load(f)

    small_dataset = golden_dataset[:5]  # For quick testing, use a smaller subset if needed
    # 2. RUN THE INJECTED PIPELINE per query
    test_cases: List[LLMTestCase] = []
    for g in small_dataset:
        result = rag.invoke(g["query"])

        test_cases.append(
            LLMTestCase(
                input=g["query"],
                actual_output=result["answer"],
                retrieval_context=[doc.page_content for doc in result["context"]],
            )
        )

    # 3. INITIALIZE JUDGE & THE THREE TRIAD METRICS
    # judge_llm = get_judge_model(active_provider)

    metrics = [
        ContextualRelevancyMetric(threshold=THRESHOLD, model=JUDGE_MODEL, include_reason=True),
        FaithfulnessMetric(threshold=THRESHOLD, model=JUDGE_MODEL, include_reason=True),
        AnswerRelevancyMetric(threshold=THRESHOLD, model=JUDGE_MODEL, include_reason=True),
    ]

    # 4. EVALUATE
    evaluate(
        test_cases=test_cases,
        metrics=metrics,
        display_config=DisplayConfig(
            results_folder="rag_eval/results",
            results_subfolder=f"rag_pipeline",
            file_type="md",
            file_output_dir=f"rag_eval/results/rag_pipeline",
        ),
        hyperparameters={"threshold": THRESHOLD, "judge_model": JUDGE_MODEL}
    )


if __name__ == "__main__":
    llm = create_llm()  # or "openai" based on your preference
    embedding_model = create_embedding_model()
    #second time with k = 2
    rag_pipeline = RAGPipeline(embedding_model, "rag/data", llm)

    # Uses JUDGE_PROVIDER from .env by default, or pass judge_provider="openai" / "ollama" to override
    run(rag_pipeline)
