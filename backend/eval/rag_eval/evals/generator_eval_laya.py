import json
from typing import List

# import confident_trace as ct
from deepeval import evaluate
from deepeval.evaluate import AsyncConfig, DisplayConfig, ErrorConfig
from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric
from deepeval.test_case import LLMTestCase
from model.llm import create_llm
from rag.generator import create_rag_generator
from typesafe_sdk._core.errors import TypeSafeAPITimeoutError


def run_gnerator_eval():
    """
    Run the evaluation for the generator component of the RAG system on 5 samples.
    """

    GOLDEN_PATH = "rag_eval/goldens/generator/generator_golden_dataset.json"
    JUDGE_MODEL = "gpt-5-nano"
    SYSTEM_ONE_MODEL = "laya"
    THRESHOLD = 0.7
    # MAX_SAMPLES = 3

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
        FaithfulnessMetric(
            threshold=THRESHOLD,
            eval_mode="system_one",
            system_one_model=SYSTEM_ONE_MODEL,
            include_reason=True,
            async_mode=False,
        ),
        # AnswerRelevancyMetric(
        #     threshold=THRESHOLD,
        #     model=JUDGE_MODEL,
        #     include_reason=True,
        #     async_mode=False,
        # ),
    ]

    evaluate(
        test_cases=test_cases,
        metrics=metrics,
        async_config=AsyncConfig(run_async=False, max_concurrent=1),
        error_config=ErrorConfig(ignore_errors=True),
        display_config=DisplayConfig(
            results_folder="rag_eval/results",
            results_subfolder="generator",
            file_type="md",
            file_output_dir="rag_eval/results/generator",
        ),
    )


if __name__ == "__main__":
    run_gnerator_eval()
