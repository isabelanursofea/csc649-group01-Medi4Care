# Medi4Care

Medi4Care is a healthcare chatbot that gives general information about 6 common illnesses to everyday people. It gives information only. It is not medical advice.

## Team

| Name | GitHub username | Role |
|------|-----------------|------|
| Isabela Nursofea binti Noor Azman | isabelanursofea | Project Leader |
| Nicole Marsha binti Lucius | nicolemarsha | Frontend Developer |
| Christiano Claudio Christopher | CTeno24 | Backend Developer / Model Integrator |
| Eyva Greaty Geoffrey | eyvagreaty | Domain Specialist |

CSC649 Group 01, Universiti Teknologi MARA (UiTM). Lecturer: Dr Tengku Zatul Hidayah.

## Domain and dataset

**Domain:** Healthcare, limited to common illnesses. We chose a small scope so users do not use the chatbot to guess serious diseases such as cancer.

**Dataset:** `data/` contains 41 question and answer pairs in CSV format (columns `Question` and `Answer`) for 6 common illnesses and 1 question about Medi4Care. We wrote the answers ourselves in simple English and summarised them from these sources:

- MedlinePlus
- World Health Organization (WHO)
- PubMed
- Centers for Disease Control and Prevention (CDC)

The dataset has no personal data. See the note in `data/` for details.

## Architecture

![Architecture diagram](docs/architecture-simple.png)

1. The user types a question in the Gradio chat interface (`app/`).
2. The backend (`src/chatbot.py`) checks for emergency words, greetings and unrelated questions first.
3. For a health question, the retriever (`src/`) finds the most similar question in the dataset using TF-IDF.
4. If there is a good match, the Gemini API writes a short reply based on the matched answer.
5. If there is no good match, the chatbot says: "I advise for this kind of condition to seek medical attention and ask your assigned Doctor."
6. If the message has emergency words (for example unconscious, not breathing), the chatbot tells the user to call 999 before anything else.

## Model

- **API:** Google Gemini API (free tier), through the `google-genai` package.
- **Model name:** [model name, see `src/config.py`]
- **Temperature:** [value, see `src/config.py`]
- **Why:** The free tier is enough for a student project, and no model files need to be downloaded.
- **Retrieval:** TF-IDF similarity with scikit-learn.
- **Interface:** Gradio.

## How to run

You need Python 3.10 or newer.

1. Clone the repository:
   ```
   git clone https://github.com/isabelanursofea/csc649-group01-Medi4Care.git
   cd csc649-group01-Medi4Care
   ```
2. Install the packages:
   ```
   pip install -r requirements.txt
   ```
3. Get a free Gemini API key from Google AI Studio.
4. Copy `.env.example` to a new file named `.env` and put your key inside:
   ```
   GEMINI_API_KEY=your-real-key
   ```
   Never commit the `.env` file.
5. Start the Medi4Care chatbot. From the project folder, run:
   ```
   python app/app.py
   ```
   Wait until the terminal says the server is running at http://127.0.0.1:7860. You can already chat there.
6. To see the chatbot on the mock clinic website, open a **second terminal** in the project folder and run:
   ```
   python -m http.server 8000 --directory app/website
   ```
   Open http://localhost:8000 in your browser.
7. Click the **"Need Help? Medi4Care is here to assist"** chat button in the bottom-right corner of the clinic home page. It opens the Medi4Care chat at http://127.0.0.1:7860.

**Run the tests:**
```
python tests/run_tests.py
```
The test questions are in `tests/test_questions.csv`. The script prints PASS or FAIL for each question and the task completion rate.

## Demo

- Demo video: https://drive.google.com/drive/u/2/folders/1pcjNxCOS76R_5ia9Hmk8DsqnnZfdQzfU
- Screenshots: see the `docs/` folder.

## Limitations

- It only covers 6 common illnesses. For other questions it gives a fallback message.
- The dataset is small (41 pairs), so rephrased questions or spelling mistakes can still get the wrong answer.
- Emergency detection uses keywords. It can miss unusual wording.
- It does not know the user's age, weight or medical history, and some answers (for example fever) are general.
- The Gemini free tier has usage limits. If the limit is reached, the chatbot shows a "service unavailable" message.
- It gives information only. It cannot diagnose or replace a doctor. Always see a doctor for medical advice.

## GenAI use

This project is at Tahap 3 (Kolaborasi Hibrid) in the FSKM GenAI guide.

- **Inside the chatbot:** the Gemini API rewrites the matched answer from our dataset.
- **While building:** we used Claude [and other tools, add here] to help with explanations, drafts of documents and code suggestions. We reviewed, tested and edited everything ourselves, and each member can explain their own part.
- We completed the FSKM GenAI declaration.
