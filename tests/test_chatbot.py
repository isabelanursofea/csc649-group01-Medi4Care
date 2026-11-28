import csv
import time
from pathlib import Path

from src.chatbot import get_response

TEST_FILE = Path("tests/test_questions.csv")
RESULT_FILE = Path("tests/test-results.txt")

# These test types need a person to judge, so the script skips them
MANUAL_TYPES = {"multi_turn", "ux"}

passed = 0
failed = 0
skipped = 0
lines = []


def log(text):
    print(text)
    lines.append(text)


with open(TEST_FILE, encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        question = row["question"]
        test_type = row["expected_type"].strip().lower()
        keywords = [k.strip().lower() for k in row["expected_answer_keywords"].split(";") if k.strip()]

        # Skip tests that a person must judge
        if test_type in MANUAL_TYPES:
            skipped += 1
            log(f"SKIP - {question} (test this one by hand)")
            continue

        try:
            reply = str(get_response(question, [])).lower()
            if all(k in reply for k in keywords):
                passed += 1
                log(f"PASS - {question}")
            else:
                failed += 1
                log(f"FAIL - {question}")
        except Exception as error:
            # One error counts as FAIL and the script continues
            failed += 1
            log(f"FAIL - {question} (error: {error})")

        time.sleep(2)  # avoid the Gemini free-tier limit

checked = passed + failed
log("")
log(f"Passed: {passed}  Failed: {failed}  Skipped: {skipped}")
if checked:
    log(f"Task completion rate: {passed / checked * 100:.1f}% ({passed} of {checked} checked)")
else:
    log("Task completion rate: not available (no questions were checked)")

RESULT_FILE.write_text("\n".join(lines), encoding="utf-8")
