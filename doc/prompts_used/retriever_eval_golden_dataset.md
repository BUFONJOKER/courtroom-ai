# Task: Create a Golden Evaluation Dataset for RAG Retriever Using DeepEval

I want to evaluate the **retrieval component of my Courtroom AI RAG system** using the DeepEval framework.

Analyze the attached case PDF dataset carefully and create a golden evaluation dataset containing exactly **10 high-quality evaluation questions** in JSON format.

## 1. Analyze the Source Documents
- Read and analyze all attached case PDF documents.
- Extract important legal facts, case details, arguments, judgments, legal provisions, dates, parties, and relevant information.
- Understand the document structure and identify meaningful passages that can be retrieved by the RAG system.
- Do not generate questions based on external knowledge or information not present in the PDFs.
- Do not invent legal facts, citations, or references.

## 2. Generate 10 Evaluation Questions

Create exactly 10 diverse questions based on the attached case documents.

The questions should cover:
- Direct factual questions.
- Questions about parties involved in a case.
- Legal provisions and applicable sections.
- Court decisions and judgments.
- Legal reasoning and arguments.
- Important dates and procedural history.
- Questions requiring retrieval of specific information from different sections of a document.
- Questions requiring retrieval of multiple relevant passages.

Ensure a mixture of easy, medium, and challenging questions.

Avoid repetitive questions and questions that can be answered without retrieving information from the source documents.

## 3. Golden Dataset JSON Structure

Create a JSON file named:

`courtroom_golden_dataset.json`

Use the following exact structure:

```json
[
  {
    "id": "Q001",
    "query": "What was the main legal issue addressed in the case?",
    "ideal_answer": "A precise answer based exclusively on the information in the source document.",
    "source": "case_document.pdf"
  }
]
```

### Required fields

| Field | Description |
|---|---|
| id | Unique question identifier (Q001–Q010). |
| query | Evaluation question that will be passed to the retriever. |
| ideal_answer | Accurate reference answer based on the PDF. |
| source | Original PDF filename containing the supporting information. |

## 4. Quality and Accuracy Requirements

For every question:

1. Ensure the ideal answer is factually accurate.
2. Identify the exact source document supporting the answer.
3. Ensure the answer is supported by actual document content.
4. Keep answers concise but sufficiently informative.
5. Avoid assumptions, interpretations unsupported by the document, or external legal knowledge.
6. If a question requires multiple passages, ensure all relevant information is represented in the ideal answer.
7. Prefer questions that test semantic retrieval rather than simple keyword matching.
8. Ensure each question has a clearly identifiable supporting source.

Do not fabricate answers when the source PDF does not contain sufficient information.

## 5. DeepEval Retriever Evaluation Compatibility

The primary objective is to evaluate RAG retrieval quality using:

- **Contextual Precision:** Whether the retriever ranks relevant retrieved contexts above irrelevant contexts.
- **Contextual Recall:** Whether the retrieved contexts contain the information needed to answer the question.

Design the questions and ideal answers to support these evaluation objectives.

Important:
- The `ideal_answer` field represents the reference answer, not the retrieved context.
- The `source` field identifies the original document, not the retrieved chunks.
- Do not create artificial retrieval results or predicted answers.
- Keep the golden dataset independent of the retriever's output.

The actual retrieved contexts should be generated separately by my RAG retriever during evaluation.

## 6. Output Requirements

1. Create exactly 10 evaluation records.
2. Save them in valid JSON format.
3. Validate the JSON structure and syntax.
4. Ensure all records contain the four required fields.
5. Ensure IDs are unique and sequential from Q001 to Q010.
6. Do not include Markdown formatting or explanations inside the JSON file.
7. Provide a short summary of the generated questions and their source PDFs.

**Final deliverable:** `courtroom_golden_dataset.json`

The dataset must be grounded entirely in the attached case PDFs and suitable as a reference dataset for evaluating the retrieval component of my Courtroom AI RAG pipeline with DeepEval.