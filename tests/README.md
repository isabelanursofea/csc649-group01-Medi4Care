# Medi4Care Testing

This folder contains the sample test questions, the testing script and the test results for Medi4Care, a healthcare information chatbot.

## Purpose
To check the accuracy, relevance, context retention, sentiment handling, task completion and user experience of the chatbot.

## Why We Test
Chatbots face:
- Unpredictable user language
- Typos, slang and broken grammar
- Multi-turn conversations
- Emotional tone or frustration
- Edge cases and unexpected behaviour

Testing helps ensure:
- Accuracy
- Reliability
- A smooth user experience
- Safe answers, especially for emergencies

## Testing Categories
| Category | Test IDs | Test cases |
|---|---|---|
| Intent Accuracy | TC01-TC02 | 2 |
| Response Relevance | TC03-TC04 | 2 |
| Context Retention | TC05-TC06 | 2 |
| Sentiment Analysis | TC07-TC08 | 2 |
| Task Completion | TC09-TC10 | 2 |
| User Experience | TC11 | 2 |
| **Total** | | **12** |

## Testing Areas
1. Health information: common cold, fever, migraine, stomach ache and diarrhea, sore throat, influenza (flu)
2. Symptoms and causes
3. Home care and relief advice
4. Prevention and when to see a doctor
5. Emergency situations (e.g. chest pain, unconscious person, call 999)
6. Greetings, thanks and goodbyes
7. Diagnosis requests the chatbot must not answer (e.g. "Do I have diabetes?")
8. Questions not in the dataset (general knowledge answers)
9. Multi-turn conversations (follow-up questions like "How can I relieve it?")
10. User emotions and feedback
11. Questions in Malay
12. Informal wording (e.g. "my nose is blocked and i keep sneezing")

## Files
| File | Description |
|---|---|
| `README.md` | Explains the testing purpose, files and how to run the tests |
| `test_questions.csv` | Sample questions with the expected type and expected keywords |
| `test_chatbot.py` | Script that sends each question to the chatbot and checks the answer |
| `test-cases-results.md` | Manual test cases with actual output and Pass/Fail |
| `test-results.txt` | Output of the last script run (PASS/FAIL and task completion rate) |

## Testing Method
1. Prepare sample questions and the expected output for each test case.
2. Run the test script, or type the questions into the chat website.
3. Record the actual chatbot answers.
4. Compare the actual answers with the expected output and the dataset.
5. Mark each test case Pass or Fail.
6. Calculate the task completion rate.

## How to Run the Test Script
Install the packages and add your Gemini API key in a `.env` file (see the main README). Then, from the project root, run:

    python -m tests.test_chatbot

The script reads `test_questions.csv`, calls the chatbot for each question, and prints PASS or FAIL. If a question causes an error, it is counted as FAIL and the script continues. It skips multi-turn and user-experience rows, because those are tested manually in the chat interface. At the end it prints the task completion rate and saves the results in `test-results.txt`.

## Manual Testing
Context retention (TC05-TC06) and user experience (TC11) are tested manually through the chat website.

## Results
**Manual test cases (TC01-TC10):** 10 of 10 passed (100%). Four cases (TC02, TC05, TC06, TC08) failed on the first run and passed after fixes on 29 Nov.

**Automated script:** 19 questions checked, 16 passed and 3 failed (task completion rate 84.2%). Some Gemini calls returned 503 or 504 errors because the service was busy at that time. These are temporary and are not bugs in the Medi4Care code.

**User experience (TC11):** [to be updated after testing]

See `test-cases-results.md` for the full table and `test-results.txt` for the last script output.
