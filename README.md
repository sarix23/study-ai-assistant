# Study Assistant API

A simple backend service that ingests lecture notes or study documents (PDF/TXT), extracts the text, and generates study-ready question & answer sets. The project is designed as a credible, useful, and incremental repository: start with a minimal viable flow, then evolve into a modular/"agentic" pipeline.

## Key idea

The app receives a document, extracts its content, and returns structured Q&A useful for studying. The MVP focuses on a narrow scope (text input → 5 Q&A pairs → JSON output). Later versions can add document-splitting, specialized question types, answer refinement, flashcards, multiple-choice quizzes, and agent-style components.

## Features (MVP)

- Accept plain text (TXT) or extracted text from PDFs.
- Use a model to generate 5 question-and-answer pairs.
- Return a structured JSON payload:
  - topic
  - questions: [{ id, text, answer, difficulty, type }]
- No database, no complex frontend — just a clean API.

## Example JSON output

{
  "topic": "Linear Algebra - Eigenvalues",
  "questions": [
    {
      "id": 1,
      "text": "What is an eigenvector?",
      "answer": "A non-zero vector whose direction is unchanged by a linear transformation...",
      "difficulty": "easy",
      "type": "short_answer"
    }
    // ...
  ]
}

## Architecture overview

Phase 1 (MVP)
- FastAPI handles file upload and endpoints.
- Backend extracts text from the uploaded document.
- A single generation step calls the model to produce Q&A.
- API returns JSON.

Phase 2 (modular / agentic)
- Toolset (MCP) exposes modular tools: `extract_text`, `split_document`, `generate_flashcards`, `generate_quiz`.
- A small pipeline of cooperating agents (Reader, Question Generator, Answer Reviewer) splits responsibilities without requiring a fully distributed system.
- Each component can be swapped or scaled independently.

## Why this is a good project
- Immediately useful: you can use it to study your own notes.
- Incremental growth: start simple, add complexity where it brings value.
- Demonstrates skills across API design (FastAPI), tooling/abstractions (MCP/tools), and agent-style architectures.

## Getting started (dev)
1. Run the FastAPI app (example):
```sh
uvicorn app.main:app --reload
```
2. POST a text payload or uploaded file to `/generate`.
3. Receive JSON with topic and Q&A.

(Keep the initial scope narrow: test with plain text, return 5 Q&A, no DB.)

## Roadmap
- Add PDF parsing and OCR fallback.
- Add question-type selection (flashcards, MCQ, true/false).
- Implement modular tools / agent pipeline for improved quality and extensibility.
- Add user preferences, difficulty calibration, and spaced repetition export.

## Contributing
Start with the MVP flow and open PRs for modularization tasks. Prioritize reproducible examples and tests.