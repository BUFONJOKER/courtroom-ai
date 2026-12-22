Rewrite the golden evaluation dataset in the attached JSON file with **exactly 5 rows**, using the attached PDF documents as the authoritative sources.

Requirements:
1. Generate exactly 5 relevant questions based on the information available in the PDFs.
2. Preserve the existing column names: `id`, `question`, and `ideal_answer`.
3. Rename the `source_session` column to `source`.
4. Ensure every question has an accurate, complete, and evidence-based ideal answer derived from the PDFs.
5. Populate the `source` column with the corresponding PDF filename for each question.
6. Maintain valid JSON formatting and the existing dataset structure.
7. Do not introduce information that is not supported by the PDFs.

**Important:** Only modify the golden dataset JSON file. Do not modify any other project files.