import json
from pathlib import Path
from typing import List

# import confident_trace as ct
from deepeval import evaluate
from deepeval.metrics import FaithfulnessMetric, AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase
from rag.generator import create_rag_generator
from model.llm import create_llm
from deepeval.evaluate import DisplayConfig


def run_gnerator_eval():
    """
    Run the evaluation for the generator component of the RAG system.
    """

    GOLDEN_PATH = "eval/rag_eval/goldens/generator/generator_golden_dataset.json"
    JUDGE_MODEL = "gpt-6-luna"
    THRESHOLD = 0.7

    with open(GOLDEN_PATH, encoding="utf-8") as f:
        golden_dataset = json.load(f)

    llm = create_llm()

    generator = create_rag_generator(llm)

    test_cases: List[LLMTestCase] = []

    for entry in golden_dataset:
        context = entry["golden_context"]
        query = entry["query"]
        answer = generator.invoke({"context": context, "question": query})

        test_case = LLMTestCase(
            input=query,
            # expected_output=entry["ideal_answer"], faithfulness and relevancy metrics don't require expected output
            retrieval_context=[context],
            actual_output=answer,
        )
        test_cases.append(test_case)

    metrics = [
        FaithfulnessMetric(threshold=THRESHOLD, model=JUDGE_MODEL, include_reason=True),
        AnswerRelevancyMetric(
            threshold=THRESHOLD, model=JUDGE_MODEL, include_reason=True
        ),
    ]

    evaluate(
        test_cases=test_cases,
        metrics=metrics,
        display_config=DisplayConfig(
            results_folder="rag_eval/results",
            results_subfolder="generator",
            file_type="md",
            file_output_dir="rag_eval/results/generator",
        ),
        hyperparameters={"threshold": THRESHOLD, "judge_model": JUDGE_MODEL}
    )


if __name__ == "__main__":
    run_gnerator_eval()
