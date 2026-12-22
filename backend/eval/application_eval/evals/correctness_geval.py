# correctness_geval.py
import json
from typing import List
from deepeval import evaluate
from deepeval.evaluate import DisplayConfig
from deepeval.metrics import GEval
from deepeval.metrics.g_eval import Rubric
from deepeval.test_case import LLMTestCase, SingleTurnParams

from model.embedding_model import create_embedding_model
from model.llm import create_llm
from rag.rag_pipeline import RAGPipeline

GOLDEN_PATH = (
    "eval/application_eval/goldens/correctness/correctness_golden_dataset.json"
)
THRESHOLD = 0.7
JUDGE_MODEL = "gpt-6-luna"  # Use OpenAI's GPT-6 Luna for evaluation


def run(rag):
    # settings = get_settings()
    # active_provider = judge_provider or settings.judge_provider

    # 1. LOAD queries
    with open(GOLDEN_PATH, encoding="utf-8") as f:
        golden_dataset = json.load(f)

    # small_dataset = golden_dataset[:5]  # For quick testing, use a smaller subset if needed
    # will use the full dataset for evaluation as it is already small enough
    small_dataset = golden_dataset
    # 2. RUN THE INJECTED PIPELINE per query
    test_cases: List[LLMTestCase] = []
    for g in small_dataset:
        result = rag.invoke(g["question"])

        test_cases.append(
            LLMTestCase(
                input=g["question"],
                actual_output=result["answer"],
                expected_output=g["ideal_answer"],
            )
        )

    # 3. INITIALIZE JUDGE & THE THREE TRIAD METRICS
    # judge_llm = get_judge_model(active_provider)

    correctness_metric = GEval(
        name="correctness",
        evaluation_steps=[
            "Compare only the factual claims in the actual output against the expected output.",
            "A claim is wrong only if it CONTRADICTS the expected output or is factually false. Judge truth, not completeness.",
            "A factually accurate answer must score at least 0.9 even if it is shorter or covers fewer points than the expected output.",
            "Do NOT deduct for brevity, missing elaboration, or omitted points --- omissions are not errors here.",
            "Additional correct information must NEVER lower the score.",
            "Reserve low scores for answers that state something contradictory or factually incorrect.",
        ],
        rubric=[
            Rubric(
                score_range=(9, 10),
                expected_outcome="All stated claims are factually correct and consistent with the expected output. No contradictions. Brevity is fine.",
            ),
            Rubric(
                score_range=(5, 8),
                expected_outcome="Mostly correct but contains one minor inaccuracy or slightly imprecise claim.",
            ),
            Rubric(
                score_range=(0, 4),
                expected_outcome="Contains a clear factual error or a claim that contradicts the expected output.",
            ),
        ],
        evaluation_params=[
            SingleTurnParams.ACTUAL_OUTPUT,
            SingleTurnParams.EXPECTED_OUTPUT,
        ],
        threshold=THRESHOLD,
        model=JUDGE_MODEL,
        strict_mode=False,
    )

    # 4. EVALUATE
    evaluate(
        test_cases=test_cases,
        metrics=[correctness_metric],
        display_config=DisplayConfig(
            results_folder="eval/application_eval/results",
            results_subfolder=f"correctness_geval",
            file_type="md",
            file_output_dir=f"eval/application_eval/results/correctness_geval",
        ),
        hyperparameters={"threshold": THRESHOLD, "judge_model": JUDGE_MODEL},
    )


if __name__ == "__main__":
    llm = create_llm()  # or "openai" based on your preference
    embedding_model = create_embedding_model()
    # second time with k = 2
    rag_pipeline = RAGPipeline(embedding_model, "rag/data", llm)

    # Uses JUDGE_PROVIDER from .env by default, or pass judge_provider="openai" / "ollama" to override
    run(rag_pipeline)
