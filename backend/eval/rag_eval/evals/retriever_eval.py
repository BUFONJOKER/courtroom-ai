import json
from pathlib import Path
from typing import List

# import confident_trace as ct
from deepeval import evaluate
from deepeval.metrics import ContextualPrecisionMetric, ContextualRecallMetric
from deepeval.test_case import LLMTestCase, RetrievedContextData
from rag.retriever import create_rag_retriever
from deepeval.evaluate import DisplayConfig


def run_retriever_eval():
    """
    Run the evaluation for the retriever component of the RAG system.
    """
    GOLDEN_PATH = "eval/rag_eval/goldens/retriever/retriever_golden_dataset_2.json"

    JUDGE_MODEL = "gpt-6-luna"
    THRESHOLD = 0.7

    HYPERPARAMETERS = {
        "retriever": "not-reranker",
        "embedding_model": "text-embedding-3-small",
        "chunk_size": 1000,
        "chunk_overlap": 150,
        "top_k": 4,
        "judge_model": JUDGE_MODEL,
        "golden_set": GOLDEN_PATH,
    }

    with open(GOLDEN_PATH, encoding="utf-8") as f:
        golden_dataset = json.load(f)

    retriever = create_rag_retriever("rag/data")

    test_cases: List[LLMTestCase] = []

    for entry in golden_dataset:
        retrieved_docs = retriever.invoke(entry["query"])
        retrieved_context: List[str | RetrievedContextData] = [
            doc.page_content for doc in retrieved_docs
        ]

        test_case = LLMTestCase(
            input=entry["query"],
            expected_output=entry["ideal_answer"],
            retrieval_context=retrieved_context,
            actual_output="(generator not used in this test case)",
        )
        test_cases.append(test_case)

    metrics = [
        ContextualPrecisionMetric(
            threshold=THRESHOLD, model=JUDGE_MODEL, include_reason=True
        ),
        ContextualRecallMetric(
            threshold=THRESHOLD, model=JUDGE_MODEL, include_reason=True
        ),
    ]

    evaluate(
        test_cases=test_cases,
        metrics=metrics,
        display_config=DisplayConfig(
            results_folder="rag_eval/results",
            results_subfolder="retriever",
            file_type="md",
            file_output_dir="rag_eval/results/retriever",
        ),
        hyperparameters=HYPERPARAMETERS,
    )


if __name__ == "__main__":
    run_retriever_eval()

# serialized_results = {
#     "hyperparameters": HYPERPARAMETERS,
#     "test_results": [
#         {
#             "name": tr.name,
#             "success": tr.success,
#             "input": tr.input,
#             "expected_output": tr.expected_output,
#             "actual_output": tr.actual_output,
#             "retrieval_context": tr.retrieval_context,
#             "metrics_data": [
#                 {
#                     "name": md.name,
#                     "score": md.score,
#                     "threshold": md.threshold,
#                     "success": md.success,
#                     "reason": md.reason,
#                 }
#                 for md in (tr.metrics_data or [])
#             ],
#         }
#         for tr in results.test_results
#     ],
# }

# OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
# with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
#     json.dump(serialized_results, f, indent=4, ensure_ascii=False)
