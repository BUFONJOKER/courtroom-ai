## Task: Enhance Courtroom AI Golden Dataset for DeepEval

I have an existing `courtroom_golden_dataset.json` and multiple attached case PDF documents.

Analyze the existing dataset and rebuild it to contain **exactly 15 challenging evaluation questions using all attached PDFs**.

### 1. Analyze Source Documents

- Read and analyze every attached PDF.
- Review the existing golden dataset and preserve accurate, useful questions where appropriate.
- Use the PDFs as the only source of information.
- Identify important legal facts, witness statements, forensic evidence, timelines, statutes, arguments, and judicial decisions.
- Ensure all answers are factually supported by the original documents.

### 2. Question Difficulty Levels

Generate exactly 15 questions using this distribution:

| Difficulty | Questions | Description |
|---|---:|---|
| Easy | 2 | Requires retrieving one clearly identifiable fact or passage. |
| Medium | 3 | Requires understanding and retrieving information from one section or multiple related passages. |
| Hard | 6 | Requires combining evidence, connecting events, or comparing information from different sections. |
| Very Hard | 4 | Requires multi-hop or cross-document retrieval, connecting multiple pieces of evidence, or identifying contradictions across different accounts. |
| **Total** | **15** | |

### 3. Examples of Question Difficulty

**Easy — Direct factual retrieval**

Example: "Which statute was cited in the case regarding the alleged offense?"

Tests whether the retriever can locate a specific legal provision.

**Medium — Multiple related facts**

Example: "What forensic findings were reported at the crime scene, and what did they indicate?"

Requires retrieving and combining related forensic details.

**Hard — Multi-section evidence retrieval**

Example: "How do the woodchipper rental records, snowplow sightings, and the defendant's explanation of the tree limbs relate to the prosecution's timeline?"

Requires retrieving and connecting evidence from different sections.

**Very Hard — Cross-document and multi-hop retrieval**

Example: "Compare the witness accounts, forensic findings, and procedural history across the relevant case documents. What evidence and inconsistencies are documented, and how do they relate to the issues considered by the appellate court?"

Requires retrieving multiple relevant passages and potentially information from multiple PDFs.

These are illustrative examples. Generate actual questions based on the attached documents, not assumptions from the examples.

### 4. Question Coverage

Prioritize questions involving:

- Multi-hop retrieval across multiple passages.
- Cross-document retrieval across different PDFs.
- Comparison of witness statements and forensic evidence.
- Contradictions and conflicting accounts.
- Legal arguments, statutes, and judicial decisions.
- Timeline reconstruction using events from different sections.
- Questions requiring multiple pieces of supporting evidence.
- A small number of genuinely unanswerable questions to test retrieval when evidence is absent.

Ensure all attached PDFs are represented where their content permits meaningful questions. Do not force connections between unrelated cases.

### 5. JSON Structure

Preserve the existing dataset's exact four-column structure:

```json
[
  {
    "id": "Q001",
    "query": "Challenging evaluation question",
    "ideal_answer": "Accurate reference answer supported by the source documents.",
    "source": "case_file.pdf"
  }
]
```

Field requirements:

- `id`: Unique sequential IDs from Q001 to Q015.
- `query`: Evaluation question.
- `ideal_answer`: Accurate reference answer based exclusively on the PDFs.
- `source`: Original PDF filename or filenames. Use an array when multiple PDFs support the answer.

Do not add difficulty or question-type fields to the JSON. Difficulty levels are only for designing and distributing the questions.

For unanswerable questions, clearly state that the supplied documents do not contain sufficient information.

### 6. DeepEval Evaluation Focus

I am using only:

- `ContextualPrecisionMetric`
- `ContextualRecallMetric`

Design questions to identify:

- Failure to retrieve relevant passages.
- Retrieval of irrelevant contexts.
- Missing evidence from different sections.
- Incomplete multi-hop retrieval.
- Failure to retrieve relevant information across multiple PDFs.

Keep the golden dataset independent of actual retriever outputs. Generate retrieved contexts separately through my RAG pipeline.

### 7. Final Instructions

- Generate exactly 15 questions.
- Use all attached PDFs.
- Follow the specified difficulty distribution.
- Preserve only four JSON columns: `id`, `query`, `ideal_answer`, `source`.
- Avoid duplicate, repetitive, and overly simple questions.
- Verify every answer against its source document.
- Validate JSON syntax and structure.
- Save the final dataset as `courtroom_golden_dataset.json`.
- Do not modify my RAG implementation, retriever, embeddings, vector database, or chunking strategy.

**Primary objective:** Build a challenging, evidence-grounded golden dataset that thoroughly tests contextual precision and contextual recall of my Courtroom AI RAG retriever.