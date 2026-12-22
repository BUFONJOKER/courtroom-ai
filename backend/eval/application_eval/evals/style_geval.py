# style_geval.py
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

    style = GEval(
        name="Style",
        evaluation_steps=[
            "Judge only the clarity, organization, and tone of the actual output, not whether it is factually correct or complete.",
            "Reward a clear, professional, neutral, and approachable tone suitable for an assistant explaining legal case records and technical research.",
            "Reward plain language and briefly explained legal or technical terms when needed; avoid unnecessary jargon, slang, and overly casual phrasing.",
            "Reward an answer structure that fits the question: concise prose for direct answers and organized lists or sections when explaining multiple facts or steps.",
            "Do not require a lecture voice, analogy, example, or legal-opinion style; do not penalize a direct answer for omitting these.",
            "Penalize confusing, needlessly formal, robotic, disorganized, or excessively conversational wording.",
            "Do NOT reward or penalize based on factual correctness, completeness, or answer length --- assess style and tone only.",
        ],
        rubric=[
            Rubric(
                score_range=(9, 10),
                expected_outcome="Clear, well-organized, professional, neutral, and approachable; technical or legal terminology is explained when useful.",
            ),
            Rubric(
                score_range=(7, 8),
                expected_outcome="Generally clear and professional, with suitable organization and only minor style issues.",
            ),
            Rubric(
                score_range=(4, 6),
                expected_outcome="Understandable but noticeably awkward, overly formal or casual, or inconsistently organized.",
            ),
            Rubric(
                score_range=(0, 3),
                expected_outcome="Confusing, disorganized, robotic, or markedly inappropriate in tone for a legal and research assistant.",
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
        metrics=[style],
        display_config=DisplayConfig(
            results_folder="eval/application_eval/results",
            results_subfolder=f"style_geval",
            file_type="md",
            file_output_dir=f"eval/application_eval/results/style_geval",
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
