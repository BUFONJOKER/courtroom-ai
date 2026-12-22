# Evaluation Results Comparison

This report compares every saved test run found under `rag_eval/results` at the time of review. The pass threshold is 0.70. Scores are rounded to three decimal places in the tables.

## Summary by evaluation type

| Evaluation | Run | Cases | Metric summary | Passes | Notes |
| --- | --- | ---: | --- | ---: | --- |
| Generator | 2026-12-09 23:38:05 | 3 | Faithfulness: 0.362 average | 0/3 | All three scored cases failed the 0.70 threshold. |
| Generator | 2026-12-09 23:50:45 | 15 | Faithfulness: 0.387 average across 3 scored cases | 0/3 scored | 12 of 15 cases timed out; this run is incomplete. |
| Retriever | `retriever_eval_results.json` | 10 | Contextual Precision: 0.919; Contextual Recall: 1.000 | 10/10 for each metric | top_k=3; golden set 1. |
| Retriever | `retriever_eval_results_2.json` | 15 | Contextual Precision: 0.954; Contextual Recall: 0.914 | 14/15 for each metric | top_k=4; golden set 2. |
| RAG pipeline | 2026-12-17 01:48:42 | 5 | Contextual Relevancy: 0.454; Faithfulness: 1.000; Answer Relevancy: 1.000 | 1/5 overall | Baseline run; report does not record chunk settings. |
| RAG pipeline | 2026-12-17 01:56:25 | 5 | Contextual Relevancy: 0.432; Faithfulness: 1.000; Answer Relevancy: 1.000 | 1/5 overall | k=2; report does not record chunk settings. |
| RAG pipeline | 2026-12-17 02:04:14 | 5 | Contextual Relevancy: 0.474; Faithfulness: 1.000; Answer Relevancy: 1.000 | 2/5 overall | k=3, chunk_size=600, chunk_overlap=100. |

## Generator evaluations

The generator evaluation measures Faithfulness. The second run requested 15 cases but returned scores for only the first three; the remaining 12 have timeout errors, not zero scores.

| Case | Topic | 2026-12-09 23:38:05 | 2026-12-09 23:50:45 |
| --- | --- | ---: | ---: |
| 0 | State v. Crafts citation | 0.414 FAIL | 0.448 FAIL |
| 1 | Connecticut murder statute | 0.502 FAIL | 0.502 FAIL |
| 2 | CRAG evaluator parameter size | 0.171 FAIL | 0.213 FAIL |
| 3 | Freezer purchase and Silver Bridge evidence | Not run | Timeout |
| 4 | CRAG Correct, Incorrect, and Ambiguous actions | Not run | Timeout |
| 5 | RAG-Sequence vs. RAG-Token | Not run | Timeout |
| 6 | Dental crown and biological evidence | Not run | Timeout |
| 7 | Equipment timeline and Crafts's explanations | Not run | Timeout |
| 8 | CRAG document segmentation and recomposition | Not run | Timeout |
| 9 | CRAG external knowledge and web reliability | Not run | Timeout |
| 10 | Corpus delicti and circumstantial-evidence standard | Not run | Timeout |
| 11 | Rationale and evidence for the Ambiguous action | Not run | Timeout |
| 12 | PopQA vs. Biography action thresholds | Not run | Timeout |
| 13 | Matching and mismatched world-leader indexes | Not run | Timeout |
| 14 | CRAG's TriviaQA score | Not run | Timeout |

On the three cases scored in both runs, scores changed only slightly: the citation and evaluator-size scores improved, while the statute score stayed the same. The 15-case run is not sufficient to assess the other 12 questions.

Sources: [3-case run JSON](./results/generator/test_run_20261209_233805.json), [15-case run JSON](./results/generator/test_run_20261209_235045.json), [3-case report](./results/generator/evaluation_20261209_233805.md), [15-case report](./results/generator/evaluation_20261209_235045.md).

## Retriever evaluations

The retriever tests use Contextual Precision and Contextual Recall. The two runs use different golden sets and different top-k values, so their aggregate scores are not a controlled comparison of top_k alone.

### Retriever golden set 1

Configuration: `not-reranker`, `text-embedding-3-small`, chunk_size=1000, chunk_overlap=150, top_k=3, judge=`gpt-5-nano`. All 10 cases passed both metrics.

| Case | Topic | Contextual Precision | Contextual Recall |
| --- | --- | ---: | ---: |
| 1 | Identify Helle and Richard Crafts and their occupations | 1.000 PASS | 1.000 PASS |
| 2 | Murder-charge statute and offense | 0.833 PASS | 1.000 PASS |
| 3 | Household purchases before Helle disappeared | 0.833 PASS | 1.000 PASS |
| 4 | Last sighting and the nanny's next-morning account | 0.806 PASS | 1.000 PASS |
| 0 | Establishing the murder and the conviction outcome | 1.000 PASS | 1.000 PASS |
| 6 | Bedroom evidence and blood-spatter analysis | 0.806 PASS | 1.000 PASS |
| 5 | Lake Zoar evidence and chainsaw connection | 1.000 PASS | 1.000 PASS |
| 9 | Circumstantial-evidence standard | 0.917 PASS | 1.000 PASS |
| 8 | Appellate challenges and court responses | 1.000 PASS | 1.000 PASS |
| 7 | First trial, retrial, verdict, and sentence | 1.000 PASS | 1.000 PASS |

### Retriever golden set 2

Configuration: `not-reranker`, `text-embedding-3-small`, chunk_size=1000, chunk_overlap=150, top_k=4, judge=`gpt-5-nano`. There are two notable misses: case 12 fails Contextual Precision; case 11 fails Contextual Recall.

| Case | Topic | Contextual Precision | Contextual Recall |
| --- | --- | ---: | ---: |
| 0 | Statute and offense | 1.000 PASS | 1.000 PASS |
| 5 | Identifying remains and evidence of woodchipper processing | 1.000 PASS | 1.000 PASS |
| 1 | RAG parametric and non-parametric memory | 1.000 PASS | 1.000 PASS |
| 14 | Exact time of the assault | 0.917 PASS | 1.000 PASS |
| 2 | RAG-Sequence and RAG-Token | 1.000 PASS | 1.000 PASS |
| 9 | Retriever ablations and BM25 | 0.833 PASS | 1.000 PASS |
| 8 | CRAG training examples and evaluator comparison | 0.917 PASS | 1.000 PASS |
| 3 | CRAG evaluator model and relevance scoring | 1.000 PASS | 1.000 PASS |
| 10 | Separating CRAG correction gains from web-search gains | 1.000 PASS | 1.000 PASS |
| 6 | Equipment rentals, sighting, and Crafts's explanation | 1.000 PASS | 1.000 PASS |
| 13 | Appeal issues and Supreme Court decision | 1.000 PASS | 1.000 PASS |
| 4 | First-trial and retrial outcomes | 1.000 PASS | 1.000 PASS |
| 12 | Evidence trail and search focus at Silver Bridge | 0.639 FAIL | 0.750 PASS |
| 11 | Original RAG behavior vs. CRAG on unreliable retrieval | 1.000 PASS | 0.000 FAIL |
| 7 | Information used for CRAG's Ambiguous action | 1.000 PASS | 0.967 PASS |

Sources: [10-case retriever results](./results/retriever/retriever_eval_results.json), [15-case retriever results](./results/retriever/retriever_eval_results_2.json).

## RAG pipeline evaluations

The same five query topics appear in all three runs. Faithfulness and Answer Relevancy scored 1.000 on every case in every run; the table below focuses on Contextual Relevancy.

| Case | Topic | Baseline run | k=2 run | k=3, 600/100 run |
| --- | --- | ---: | ---: | ---: |
| 0 | State v. Crafts citation | 0.235 FAIL | 0.182 FAIL | 0.231 FAIL |
| 1 | Connecticut murder statute | 0.133 FAIL | 0.143 FAIL | 0.100 FAIL |
| 2 | CRAG evaluator parameter size | 0.462 FAIL | 0.333 FAIL | 0.273 FAIL |
| 3 | Freezer purchase and Silver Bridge evidence | 0.588 FAIL | 0.500 FAIL | 0.889 PASS |
| 4 | CRAG Correct, Incorrect, and Ambiguous actions | 0.850 PASS | 1.000 PASS | 0.875 PASS |
| **Average** | | **0.454** | **0.432** | **0.474** |
| **Passed** | | **1/5** | **1/5** | **2/5** |

The latest run has the best aggregate Contextual Relevancy, with a large improvement on case 3. It is not a clean k-only comparison: the latest report explicitly uses chunk_size=600 and chunk_overlap=100, while the earlier reports do not record chunk settings. Cases 0-2 remain below threshold in every run.

Sources: [baseline report](./results/rag_pipeline/evaluation_20261217_014842.md), [k=2 report](./results/rag_pipeline/evaluation_20261217_015625_k_2.md), [k=3 and 600/100 report](./results/rag_pipeline/evaluation_20261217_020414.md). Corresponding structured results: [baseline JSON](./results/rag_pipeline/test_run_20261217_014842.json), [k=2 JSON](./results/rag_pipeline/test_run_20261217_015625.json), [k=3 JSON](./results/rag_pipeline/test_run_20261217_020414.json).

## Overall findings

1. **Pipeline retrieval context is the main measured weakness.** Pipeline Faithfulness and Answer Relevancy are consistently 1.000, but Contextual Relevancy passes only 1-2 of the five cases. The citation, statute, and CRAG evaluator-size questions repeatedly fail.
2. **The retriever standalone results are stronger, but not directly comparable to the pipeline results.** They use different golden sets, query counts, top_k values, and metrics. The second retriever set also exposes recall and precision gaps in cases 11 and 12.
3. **Generator faithfulness evidence is incomplete.** All three scored questions fail, but the 15-case run timed out on 12 cases. Treat the observed 0.387 mean as the mean of only three scored cases, not the full dataset.
4. **Further tuning should be controlled.** Keep the chunking configuration and test set fixed while comparing top_k; record the exact chunking, model, and retriever settings with each run. Rebuild the index whenever chunking or source documents change.
