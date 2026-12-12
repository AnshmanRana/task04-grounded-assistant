# Task 04 – Capstone: Grounded Assistant

A small beginner C programming assistant that answers only from its local notes.

## Features
- **Grounded answers:** retrieves a paragraph from the local `documents/` folder and displays its filename.
- **Guardrails:** refuses off-topic questions and a small set of unsafe requests.
- **Evaluation:** `evaluation/evaluation_set.json` contains test questions and expected outcomes. `evaluate.py` reports PASS/FAIL, score, and accuracy.
- **Usage measurement:** reports an approximate word-based token count for the question and retrieved text/answer. This is an estimate, not an exact model tokenizer count. The project makes no paid API calls, so API cost is ₹0.

## Requirements
- Python 3.10 or newer
- No external packages are required.

## Run the assistant
```bash
python app.py
```
Type `exit` to stop.

## Run the evaluation
```bash
python evaluate.py
```

## Run unit tests
```bash
python -m unittest discover -s tests -v
```

## Project structure
- `app.py` – assistant, retrieval, guardrails, and usage estimate
- `documents/` – trusted C programming notes
- `evaluation/evaluation_set.json` – evaluation questions and expected results
- `evaluate.py` – scoring and usage report
- `tests/` – automated unit tests

## Design note and limitations
This is a small educational, extractive assistant. It returns matching text from its notes rather than generating new explanations. The guardrail phrase lists are basic demonstrations, not a complete safety system. The token count is a word-based estimate and should not be treated as an exact tokenizer count.
