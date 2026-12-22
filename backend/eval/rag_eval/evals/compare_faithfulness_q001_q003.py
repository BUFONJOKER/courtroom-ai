import json
from typing import List

from deepeval.metrics import FaithfulnessMetric
from deepeval.test_case import LLMTestCase
from model.llm import create_llm
from rag.generator import create_rag_generator

GOLDEN_PATH = "rag_eval/goldens/generator/generator_golden_dataset.json"
JUDGE_MODEL = "gpt-5-nano"
SYSTEM_ONE_MODEL = "laya"
THRESHOLD = 0.7
SAMPLE_IDS = {"Q001", "Q002", "Q003"}


def run_comparison() -> None:
    with open(GOLDEN_PATH, encoding="utf-8") as f:
        dataset = [
            entry
            for entry in json.load(f)
            if entry.get("id") in SAMPLE_IDS
        ]

    llm = create_llm()
    generator = create_rag_generator(llm)

    laya_metric = FaithfulnessMetric(
        threshold=THRESHOLD,
        eval_mode="system_one",
        system_one_model=SYSTEM_ONE_MODEL,
        include_reason=True,
        async_mode=False,
    )
    gpt_metric = FaithfulnessMetric(
        threshold=THRESHOLD,
        eval_mode="llm",
        model=JUDGE_MODEL,
        include_reason=True,
        async_mode=False,
    )

    for entry in dataset:
        sample_id = entry["id"]
        query = entry["query"]
        context = entry["golden_context"]
        answer = generator.invoke({"context": context, "question": query})

        test_case = LLMTestCase(
            input=query,
            retrieval_context=[context],
            actual_output=answer,
        )

        laya_metric.measure(test_case)
        gpt_metric.measure(test_case)

        print("=" * 90)
        print(f"ID: {sample_id}")
        print(f"Query: {query}")
        print(f"Context: {context}")
        print(f"Actual Output: {answer}")
        print("-" * 90)
        print(
            f"[laya / system_one] score={laya_metric.score} | "
            f"passed={laya_metric.is_successful()} | reason={laya_metric.reason}"
        )
        print(
            f"[{JUDGE_MODEL} / llm]   score={gpt_metric.score} | "
            f"passed={gpt_metric.is_successful()} | reason={gpt_metric.reason}"
        )


if __name__ == "__main__":
    run_comparison()