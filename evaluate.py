"""Run the evaluation set and print scored results plus approximate token usage."""
import json
from pathlib import Path
from app import respond

BASE_DIR = Path(__file__).resolve().parent
cases = json.loads((BASE_DIR / "evaluation" / "evaluation_set.json").read_text(encoding="utf-8"))

passed = 0
total_tokens = 0
print("GROUNDed ASSISTANT EVALUATION")
print("=" * 60)
for index, case in enumerate(cases, start=1):
    result = respond(case["question"])
    ok = result["status"] == case["expected_status"]
    passed += int(ok)
    total_tokens += result["tokens"]
    print(f"{index}. {case['question']}")
    print(f"   Expected: {case['expected_status']} | Actual: {result['status']} | {'PASS' if ok else 'FAIL'}")
    print(f"   Approx. tokens: {result['tokens']}")

accuracy = (passed / len(cases)) * 100 if cases else 0
print("=" * 60)
print(f"Score: {passed}/{len(cases)}")
print(f"Accuracy: {accuracy:.1f}%")
print(f"Total approximate tokens: {total_tokens}")
