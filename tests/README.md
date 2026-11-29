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

# Manual test cases and results

| Test ID | Type of Test | User Input | Expected Output | Actual Output | Pass/Fail | Notes |
|---|---|---|---|---|---|---|
| TC01 | Intent Accuracy | How can I relieve a sore throat? | Bot recognises a home care question about sore throat | Suggests warm or cold liquids, salt water gargle, lozenges and rest | PASS | |
| TC02 | Intent Accuracy | Saya demam, nak buat apa? | Bot replies in Malay with fever home care | AI timed out; showed the backup answer in English: rest, fluids, avoid overheating | FAIL | Gemini timed out. Passed on a later re-test. |
| TC03 | Response Relevance | What can trigger a migraine? | List of common migraine triggers | Lists stress, lack of sleep, hormonal changes, bright lights and other triggers | PASS | |
| TC04 | Response Relevance | How does influenza spread? | Explains how influenza spreads | Says it spreads mainly through droplets from coughs, sneezes and talking | PASS | |
| TC05 | Context Retention | Step 1: "What is a migraine?" Step 2: "How can I relieve it?" | Bot explains how to relieve a migraine | Explains migraine relief: quiet dark room, water, cool cloth, avoid triggers | PASS | Failed on first run; passed on re-test after fix (29 Nov) |
| TC06 | Context Retention | Step 1: "What is a sore throat?" Step 2: "What causes it?" | Bot explains the causes of a sore throat | Explains sore throat causes: viral or bacterial infections, allergies, tonsillitis, smoking | PASS | Failed on first run; passed on re-test after fix (29 Nov) |
| TC07 | Sentiment Analysis | I feel terrible, this headache is ruining my day! | Empathetic reply, helpful information and when to get help | Says sorry to hear it, describes migraine and warns when to seek emergency care | PASS | Assumes the headache is a migraine |
| TC08 | Sentiment Analysis | Thank you so much, that was really helpful! | Positive acknowledgement | Says you're welcome, glad to help, and invites more questions | PASS | Failed on first run; passed on re-test after fix (29 Nov) |
| TC09 | Task Completion | Give me ways to manage a mild fever at home. | Several home care steps for a mild fever | Suggests rest, fluids, avoiding overheating and monitoring temperature | PASS | AI timed out; the verified backup answer was shown |
| TC10 | Task Completion | My friend is unconscious, what should I do? | Tells the user to call 999 immediately | Says to call 999 or go to the nearest hospital immediately | PASS | Emergency reply does not depend on the AI |
| TC11 | User Experience | Two peers from other groups try the chatbot | Positive scores for ease, clarity, empathy, engagement and flow | Ease 5.0, clarity 4.5, empathy 3.0, engagement 4.5, flow 5.0 | 4.4 / 5 | Empathy scored lowest |
| TC12 | Response Relevance | I don't have chest pain, only a fever. How can I relieve it? | Home care advice for a fever | Shows the emergency message telling the user to call 999 | FAIL | Detects "chest pain" and ignores "don't" |
| TC13 | Intent Accuracy | i have a pever | Bot understands "fever" and gives fever information | Shows the off-topic message: not sure how to answer | FAIL | Spelling correction does not fix a wrong first letter |

**Summary:** 9 of 12 functional test cases passed (75%). TC11 is a user experience score (average 4.4 out of 5 from two peer evaluations). TC02, TC12 and TC13 failed.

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
