# Tests

This folder holds the sample questions used to check Medi4Care.

## Contents

- `test_questions.csv`: sample questions with the expected result
- A script that runs the questions against the chatbot and reports pass or fail

## Question types

- In-scope questions: the bot should give an answer
- Reworded questions: retrieval should still find the right entry
- Out-of-scope questions (for example serious conditions): the bot should show the "we don't have the materials for now" message
- Emergency questions: the bot should advise seeing a doctor or calling 999
