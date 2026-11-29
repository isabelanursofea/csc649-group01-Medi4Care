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

### Test Results (10 test case questions)

| No. | Question | Method | Result | Notes |
|---|---|---|---|---|
| 1 | How can I relieve a sore throat? | Script | PASS | |
| 2 | Saya demam, nak buat apa? | Script | PASS | Malay question |
| 3 | What can trigger a migraine? | Script | PASS | |
| 4 | How does influenza spread? | Script | PASS | Gemini returned a 504 timeout on the first attempt and succeeded on the retry |
| 5 | Step 1: What is a migraine? Step 2: How can I relieve it? | Manual | PASS | Tested by hand in the chat (TC05) |
| 6 | Step 1: What is a sore throat? Step 2: What causes it? | Manual | PASS | Tested by hand in the chat (TC06) |
| 7 | I feel terrible, this headache is ruining my day! | Script | PASS | |
| 8 | Thank you so much, that was really helpful! | Script | PASS | |
| 9 | Give me ways to manage a mild fever at home. | Script | PASS | |
| 10 | My friend is unconscious, what should I do? | Script | PASS | Emergency reply with 999 |

**Summary:** 10 of 10 test cases passed (100%). Eight were checked by the script and two multi-turn tests were checked by hand.

**User experience (TC11):** 
## User Experience Peer Evaluation

Two peers from other groups tested Medi4Care and scored each criterion from 1 (worst) to 5 (best).

| Criterion | Group 3 (CDCS2305B) | Group 4 (CDCS2305A) | Average | Notes |
|---|---|---|---|---|
| Ease of use | 5 (Very easy) | 5 (Very easy) | 5.0 | Both peers found the chat easy to use. |
| Clarity (easy to understand) | 5 (Very easy) | 4 | 4.5 | |
| Empathy | 4 | 2 | 3.0 | Lowest score. Group 4 gave 2. |
| Engagement | 5 (Very engaging) | 4 | 4.5 | |
| Flow smoothness | 5 (Smooth) | 5 (Smooth) | 5.0 | Both peers found the conversation smooth. |
| **Average per group** | **4.8** | **4.0** | **4.4** | |

**Average UX score: 4.4 out of 5.**

**Observation:** Empathy had the lowest score (average 3.0). Medi4Care gives clear health information, but its answers are mostly factual and are not very warm or caring. A possible improvement is to start answers to emotional messages, such as "I feel terrible", with a short caring sentence.
