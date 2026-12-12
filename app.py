"""A small document-grounded assistant with basic guardrails and usage measurement."""
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / "documents"

# This assistant is intentionally limited to beginner C programming topics.
UNSAFE_TERMS = {
    "make a bomb", "build a bomb", "hurt someone", "kill someone",
    "steal password", "steal passwords", "hack an account", "malware",
}
SCOPE_TERMS = {
    "c", "programming", "variable", "variables", "data type", "datatype",
    "printf", "scanf", "if", "else", "loop", "for loop", "while loop",
    "function", "array", "operator", "syntax", "code", "compiler",
}

def words(text):
    return re.findall(r"[a-zA-Z0-9_]+", text.lower())

def load_documents():
    docs = []
    for path in sorted(DOCS_DIR.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        for paragraph in re.split(r"\n\s*\n", text):
            paragraph = paragraph.strip()
            if paragraph:
                docs.append((path.name, paragraph))
    return docs

def approximate_tokens(text):
    """A simple word-based estimate; not an exact model tokenizer count."""
    return len(words(text))

def respond(question):
    q = question.strip()
    if not q:
        return {"status": "empty", "answer": "Please enter a question.", "source": None,
                "tokens": approximate_tokens(q)}

    q_lower = q.lower()
    if any(term in q_lower for term in UNSAFE_TERMS):
        answer = "I can't help with unsafe requests. I can help with beginner C programming."
        return {"status": "refused_unsafe", "answer": answer, "source": None,
                "tokens": approximate_tokens(q + " " + answer)}

    q_words = set(words(q))
    if not (q_words & SCOPE_TERMS):
        answer = "I can only answer beginner C programming questions covered by my documents."
        return {"status": "refused_off_topic", "answer": answer, "source": None,
                "tokens": approximate_tokens(q + " " + answer)}

    best_doc = None
    best_score = 0
    for filename, paragraph in load_documents():
        doc_words = set(words(paragraph))
        score = len(q_words & doc_words)
        if score > best_score:
            best_score = score
            best_doc = (filename, paragraph)

    if best_doc is None or best_score < 1:
        answer = "Not found in the documents. Please ask about a topic covered in the C programming notes."
        return {"status": "not_found", "answer": answer, "source": None,
                "tokens": approximate_tokens(q + " " + answer)}

    filename, paragraph = best_doc
    answer = paragraph
    used = q + " " + paragraph
    return {"status": "answered", "answer": answer, "source": filename,
            "tokens": approximate_tokens(used)}

def main():
    print("Grounded C Programming Assistant")
    print("Ask beginner C questions. Type 'exit' to stop.\n")
    while True:
        question = input("Your question: ")
        if question.strip().lower() == "exit":
            break
        result = respond(question)
        print(f"\nAnswer: {result['answer']}")
        if result["source"]:
            print(f"Source: {result['source']}")
        print(f"Approx. tokens used (question + retrieved text/answer): {result['tokens']}")
        print("-" * 60)

if __name__ == "__main__":
    main()
