# Completeness Evaluation Analysis

## Purpose

This report summarizes the completeness GEval runs completed before and after the generator prompt change.

It uses only the saved evaluation reports:

- [Before prompt change](evaluation_20261222_230135.md)
- [After prompt change](evaluation_20261222_231227.md)

No evaluation code or model-dependent code was rerun while creating this analysis.

## Aggregate Results

| Run | Average Score | Pass Rate | Passed | Failed |
|---|---:|---:|---:|---:|
| Before prompt change | 0.50 | 40% | 2 | 3 |
| After prompt change | 0.54 | 60% | 3 | 2 |

The pass rate improved by 20 percentage points and the average score improved by 0.04.

## Test Case Results

| Test Case | Topic | Before | After | Assessment |
|---|---|---:|---:|---|
| `test_case_0` | CRAG retrieval-quality actions | 0.70, pass | 0.70, pass | Maintained. The three actions and their main knowledge sources were covered. |
| `test_case_1` | CRAG document refinement | 0.10, fail | 0.20, fail | Improved. The model no longer completely refused, but omitted nearly all refinement steps. |
| `test_case_2` | RAG-Sequence versus RAG-Token | 0.60, fail | 0.70, pass | Improved. The core distinction, latent-variable treatment, and marginalization were clearer. |
| `test_case_3` | RAG memory components | 0.90, pass | 0.90, pass | Maintained. Both memory components and index hot-swapping were covered. |
| `test_case_4` | Helle Crafts evidence | 0.20, fail | 0.20, fail | No score improvement. The response omitted most specific forensic evidence and the advance equipment preparations. |

## Detailed Test Analysis

### `test_case_0` - Passed both times

**Question:** What are the three retrieval-quality actions used by CRAG, and what knowledge sources does each action use?

**Expected coverage**

- `Correct`
- `Incorrect`
- `Ambiguous`
- Confidence-score and lightweight-evaluator basis
- Internal refinement or external web knowledge

**Why it passed**

Both responses identified all three actions and the Correct/Incorrect/Ambiguous knowledge sources.

**Why it did not receive a higher score**

The responses omitted several implementation details:

- Confidence scores triggering the actions
- Refinement of Correct documents into relevant knowledge strips
- Discarding Incorrect documents before web search
- Combining refined internal knowledge with external knowledge for Ambiguous

### `test_case_1` - Failed before and after

**Question:** How does CRAG refine a retrieved document before passing knowledge to the generator?

**Why it failed before**

The model said it did not have enough information and only repeated that CRAG uses refinement and a retrieval evaluator.

**Why it improved but still failed after**

The updated response at least mentioned query relevance, confidence levels, and general refinement. It still omitted:

- Decomposition into knowledge strips
- Scoring each strip for relevance
- Filtering irrelevant strips
- Recomposing relevant strips in order
- Treating short documents as individual strips
- Dividing longer documents into smaller units

**Root cause**

The available retrieved context did not contain the full knowledge-refinement section. The prompt can encourage synthesis, but it cannot add missing source evidence.

### `test_case_2` - Failed, then passed

**Question:** What are RAG-Sequence and RAG-Token, and how do they differ in their use of retrieved documents?

**Improvement after the prompt change**

The after-change response:

- Clearly distinguished one-document versus per-token document use
- Explained RAG-Sequence latent-document marginalization
- Described RAG-Token using a different document for output tokens

**Why it still did not receive a perfect score**

It omitted:

- Marginalization over document-conditioned token probabilities
- Dense Passage Retriever details
- The pretrained encoder-decoder architecture

### `test_case_3` - Passed both times

**Question:** What two memory components does RAG combine, and how can knowledge be updated without retraining?

**Why it passed**

The responses identified:

- Parametric seq2seq memory
- Non-parametric dense Wikipedia-index memory
- Knowledge updates by swapping or hot-swapping the index

**Minor omissions**

The prompt results did not consistently mention:

- Fine-tuning
- Wikipedia passages
- Replacement at test time
- The generator as the component not retrained

### `test_case_4` - Failed before and after

**Question:** What evidence established that Helle Crafts was killed and supported Richard Crafts's murder conviction?

**Evidence still missed**

Both responses missed most of the expected forensic and circumstantial details:

- Porcelain-and-metal dental crown matched to Helle's dental records
- Human tissue and severed fingernail
- Blonde hair and bone fragments
- Type O-positive blood
- Mattress blood-spatter pattern
- Chainsaw recovered from Lake Zoar
- Restored chainsaw serial number
- Chest freezer preparation
- Truck and woodchipper rentals
- Contradictory equipment explanations

**Evidence covered**

The newer response mentioned the general combination of physical evidence and conflicting accounts, plus:

- Helle's name on an envelope near the Silver Bridge
- A woodchipper debris field
- Crafts's conflicting explanations
- Jury conviction and appellate affirmation

**Root cause**

The three-chunk retrieval window did not retrieve enough dispersed evidence from the case PDF.

## Prompt Change Assessment

The updated prompt in [generator.py](../../../../../../rag/generator.py) tells the model to:

- Identify every relevant fact in the supplied context
- Synthesize relevant facts into a complete answer
- Address every part of the question
- Include supporting details
- Avoid unsupported facts
- Abstain only when the context contains no relevant information

### What improved

- Reduced complete abstention for `test_case_1`
- Improved the RAG-Sequence/RAG-Token answer from 0.60 to 0.70
- Increased the pass rate from 40% to 60%
- Encouraged more complete and structured responses

### What did not improve

- The prompt could not supply evidence absent from retrieved context
- `test_case_4` remained unchanged at 0.20
- `test_case_1` remained incomplete for the same retrieval reason

## Root Causes

### 1. Retrieval count is too small

The retriever is currently configured with `k = 3`. The relevant evidence for the Helle Crafts question is spread across several PDF sections and was not fully retrieved.

### 2. Small chunks fragment evidence

PDF text is split into 600-character chunks with 100-character overlap. A complete answer may require multiple related chunks.

### 3. The generator is constrained to the retrieved context

The system prompt explicitly prohibits using information outside the retrieved context. If important evidence is missing, a better prompt cannot reconstruct it.

### 4. Retrieved chunks are not source-aware enough

There is no mechanism requiring coverage across:

- The source PDF named by the golden dataset
- The relevant PDF page or section
- All chunks needed to answer a multi-part question

### 5. Completeness GEval is strict

The metric compares the answer against every expected key point and penalizes omissions. A partially correct answer can therefore remain below the 0.70 threshold.

## Recommended Future Approach

### Priority 1: Improve retrieval coverage

- Increase `k` for broad, multi-part questions
- Experiment with source-filtered retrieval using the golden `source` field
- Retrieve by both semantic similarity and page or section metadata
- Evaluate the top-3, top-5, top-8, and top-10 retrieval results

### Priority 2: Improve chunking

- Increase chunk size for more complete sections
- Increase overlap so that related sentences remain together
- Split by semantic sections rather than only character count
- Store section and heading metadata

### Priority 3: Add evidence coverage validation

Before generation, check whether retrieved chunks contain enough likely evidence. Route weak retrieval cases to broader retrieval or an explicit insufficient-context response.

### Priority 4: Keep the stronger synthesis prompt

The updated prompt is a reasonable improvement. It should be retained while retrieval is fixed, because it encourages completeness and reduces unjustified abstention.

### Priority 5: Add a targeted retrieval test suite

Measure separately:

- Which source file was retrieved
- Which page or section was retrieved
- Whether each expected key point exists in the context
- Whether the retriever, generator, and final answer are complete

This separates retrieval failures from generation failures and makes future tuning more reliable.
