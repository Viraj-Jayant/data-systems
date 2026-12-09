# Tender Review Agentic System: Initial Plan (v1, non-RAG)

> The architecture is opinionated, designed and vetted by the project owner. The documentation was generated with AI.

## Goal

Review a tender proposal against the tender's requirements and produce an evaluation report with a draft recommendation. A human makes the final call.

v1 does not use RAG. The proposal is read as a fixed set of PDF page slices, and the LLM sees only those slices.

## Inputs

| Input | Format | Sent to LLM? | Purpose |
|---|---|---|---|
| Tender requirement document | docx, md, pdf | Yes (parsed text) | Source of requirements |
| Tender proposal | pdf | Yes (selected slices only) | Bidder's response |
| Tender template | pdf | No | Reference for page length and keyword checks |

Text only. Images and other non-text content are ignored.

## Flow

```
 tender requirement doc        tender proposal (pdf)        tender template
          |                            |                          :
          v                            v                          :
 +------------------+       +----------------------+              :
 | 1  Requirement   |       | 2  Reader + Slicer   |<.............:
 |    Intake (LLM)  |       |    (no LLM)          |   page count +
 +------------------+       +----------------------+   keyword anchor
          |                    |              |
          |            hash found in      hash not found
          |            bookkeeping            |
          |                    |              v
          |                    |    +----------------------+
          |                    |    | 3  Proposal          |
          |                    |    |    Summarizer (LLM)  |
          |                    |    +----------------------+
          |                    |              |
          |                    v              v
          |              stored proposal summary
          |                         |
          +------------+------------+
                       v
            +----------------------+
            | 4  Tender Reviewer   |
            |    (LLM)             |
            +----------------------+
                       |
                       v
      evaluation report + draft recommendation
      (stored, waiting for human review)
```

Sequencing:

- (1) and (2) run in parallel.
- (2) -> (3) -> (4).
- If the proposal's hash is already in bookkeeping, a current summary exists, so (2) stops after the hash check and (3) is skipped. (4) uses the stored summary.

## Components

### 1. Tender Requirement Intake

Augmented LLM, single pass.

- Reads the raw file through the reader tool (docx, md, pdf).
- Parses the text into key-value pairs defined by a Pydantic contract.
- Outputs one standardized JSON object for the tender requirements.
- Caches the raw text and the parsed JSON in memory, so re-running on the same document costs no tokens.

### 2. Tender Proposal Reader and Slicer

No LLM.

1. Bookkeeping check: compute a SHA-256 digest of the proposal's file properties and look it up in the bookkeeping store. A hit means an untampered proposal already has a stored summary, so the rest of this step and step 3 are skipped.
2. Pre-read validation against the tender template:
   - the page count matches the expected length
   - a lightweight keyword search finds the expected sections
3. Reads the proposal and keeps the required pages in memory as PDF slices.

The template is only an anchor for these checks. It is never sent to the LLM.

### 3. Tender Proposal Summarizer

Augmented LLM.

- Input: the PDF slices from step 2.
- Output: JSON that follows the proposal summary contract.
- Stores the proposal summary.
- Writes the bookkeeping record: a SHA-256 digest of the file properties (file size, file type, modified datetime; the exact set is still to be decided).

### 4. Tender Reviewer

Augmented LLM.

- Compares the requirement JSON (from step 1) with the proposal summary JSON (from step 3, or from storage).
- Evaluates each tender requirement against the proposal details.
- Generates the evaluation report and a draft recommendation.
- Stores both for human review.

## Contracts

Every augmented LLM and sub-agent output includes:

| Field | Meaning |
|---|---|
| `confidence` | How sure the step is about its output |
| `provenance` | Where each claim came from (document, page, section) |
| `in_scope` | What the output covers |
| `out_of_scope` | What it does not cover or could not determine |

Contracts to define:

- Tender requirements (step 1)
- Proposal summary (step 3)
- Evaluation report and draft recommendation (step 4)

## Storage

| What | Where |
|---|---|
| Raw tender text, parsed tender JSON | In-memory cache |
| Proposal slices | In memory, for the current run only |
| Bookkeeping (hash digest per proposal) | SQLite, a Parquet file or a Delta table (to be decided) |
| Proposal summaries | Persistent store (to be decided) |
| Evaluation reports and draft recommendations | Persistent store, flagged as pending human review |

## Tech

- Agent and LLM orchestration: Google ADK.
- Reader tool shared by the intake steps: docx, md and pdf, text only.

## Out of scope for the prototype: RAG

Planned for a later version:

- Chunking with MarkItDown and LangChain text splitters.
- Tools, including a RAG tool that searches a vector store:
  - embeds the RAG query text with the same embedding model used for indexing
  - runs a semantic search against the vector database, using metadata filters where possible

## Open decisions

- Exact file properties that go into the SHA-256 digest.
- Bookkeeping store: SQLite, Parquet or Delta table.
- Where proposal summaries and reports are stored.
- Which pages to slice from the proposal, and the keyword list used for validation.
