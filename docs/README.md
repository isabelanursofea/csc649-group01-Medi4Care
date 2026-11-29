# Medi4Care Project Documentation

This folder contains the supporting documentation for the CSC649 Medi4Care healthcare chatbot project.

## Project Information
- **Project title:** Medi4Care: Healthcare Information Chatbot
- **Domain:** Healthcare
- **Group:** CSC649 Group 01

### Team
| Name | GitHub username | Role |
|---|---|---|
| Isabela Nursofea binti Noor Azman | isabelanursofea | Project Leader |
| Nicole Marsha binti Lucius | nicolemarsha | Frontend Developer |
| Christiano Claudio Christopher | CTeno24 | Backend Developer / Model Integrator |
| Eyva Greaty Geoffrey | eyvagreaty | Domain Specialist |

## 1. System Architecture
Medi4Care combines a small verified Q&A dataset with generative AI. It first looks for an answer in its own dataset, then uses Google Gemini to write a clear, friendly reply.

| Component | Description |
|---|---|
| Chat interface | Gradio chat window and a mock clinic website (`app/`) |
| Backend | `get_response()` in `src/chatbot.py` coordinates all the steps |
| Safety checks | Emergency words (English and Malay, with typo tolerance), greetings and off-topic detection (`src/text_checks.py`) |
| Q&A dataset | 41 healthcare question-and-answer pairs (`data/healthcare_qa.csv`) |
| Retriever | TF-IDF and cosine similarity, top 3 matches, minimum score 0.12 (`src/retrieval.py`) |
| Google Gemini | Writes the final answer (`gemini-3.1-flash-lite`, temperature 0.2) |

### System Workflow
1. The user types a question in the chat interface.
2. The backend checks for emergency words and replies with the 999 message if it finds any.
3. Greetings, thanks and goodbyes get a friendly reply.
4. Follow-up questions and Malay words are understood and converted.
5. If the question is not health related, the bot gives an off-topic message without calling Gemini.
6. The retriever finds the top 3 matching Q&A pairs.
7. If the match score is at least 0.12, Gemini answers using the matched Q&A.
8. If there is no good match, Gemini answers from its general knowledge and adds a "see a doctor" note and a disclaimer.
9. If Gemini is unavailable, the bot shows the closest dataset answer or a "service unavailable" message.
10. The reply is shown in the chat.

### Diagrams
![Architecture diagram](architecture-simple.png)

## 2. Meeting Notes
This section records the group's meetings, progress, decisions and follow-up actions for the Medi4Care project.

### Meeting 1 - Project Planning and Repository Setup
- **Date:** 12 November 2026
- **Platform:** Google Meet
- **Attendees:** Isabela, Nicole, Christiano, Eyva

**Discussion and decisions**
- Chose healthcare (common illnesses) as the project domain and Medi4Care as the project title.
- Divided the work among the members.
- Chose GitHub for collaboration, with GitHub Issues and a Project board to track tasks.
- Agreed to use feature branches and pull requests, and to review each other's pull requests before merging.

**Action items**
- Isabela: create the repository and manage the tasks.
- Nicole: develop the chatbot frontend.
- Christiano: develop the backend and the Gemini integration.
- Eyva: prepare the healthcare Q&A dataset.

### Meeting 2 - Frontend, Backend and Dataset Progress
- **Dates:** 14, 21, 23, 24 and 27 November 2026
- **Platform:** WhatsApp
- **Attendees:** Isabela, Nicole, Christiano, Eyva

**Project progress**
- Nicole built the Gradio chat interface and the mock clinic website.
- Christiano built the backend: emergency checks, the TF-IDF retriever and the Gemini integration.
- Eyva cleaned the dataset and prepared the 41 healthcare Q&A pairs.
- Isabela coordinated the work and the documentation.
- Connected the frontend to the backend and checked that the whole system works.
- Fixed problems found while testing, such as follow-up questions and Malay questions.

**Action items**
- Finish the remaining development tasks.
- Review teammates' pull requests before merging.
- Keep each member's GitHub contributions going.

### Meeting 3 - Final Preparation
- **Date:** 28 November 2026
- **Platform:** Discord
- **Attendees:** Isabela, Nicole, Christiano, Eyva

**Project progress**
- Prepared the presentation slides.
- Prepared the test cases and the testing script.
- Planned the demo video.
- Updated the README, the architecture diagram and the documentation in `docs/`.

**Action items**
- Everyone: slides
- Isabela: test cases and results
- Christiano: demo video

### Collaboration Summary
We split the work by role and tracked it with GitHub Issues and a Project board. Each change was made on its own feature branch and merged through a pull request. A teammate reviewed every pull request, and we asked for changes when something was wrong, for example in the README. We discussed progress on Google Meet, WhatsApp and Discord.

## 3. Presentation Materials
- Presentation Slides: https://drive.google.com/drive/u/2/folders/1pcjNxCOS76R_5ia9Hmk8DsqnnZfdQzfU
- Chatbot demonstration video link: https://drive.google.com/drive/u/2/folders/1pcjNxCOS76R_5ia9Hmk8DsqnnZfdQzfU

## 4. System Screenshots

The screenshots demonstrate:

<img width="1596" height="732" alt="image" src="https://github.com/user-attachments/assets/dc7d8158-66a2-4e96-b040-096276184775" />
The figure shows the website of the Medi4Care

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/53838516-5b52-4028-8dc6-8c69eeb064a4" />
The figure shows the main interface of Medi4Care. It includes the welcome message, four suggested questions, the question box, a notice that the chatbot gives general information only and not medical advice, and a privacy reminder.

<img width="1456" height="819" alt="image" src="https://github.com/user-attachments/assets/674204cd-94b6-4f3c-9075-bc6ede8780e7" />
The figure shows a user asking "What is the common cold?" by clicking a suggested question. Medi4Care replies that the common cold is a mild viral infection of the nose and throat that usually improves on its own. The answer ends with a disclaimer that this is general health information only, not medical advice, and asks the user to consult a healthcare professional.

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/04281a48-51a1-4ff3-ab68-35dacf82f702" />
The figure shows a user typing that they have chest pain and cannot breathe. Medi4Care replies immediately with the emergency message to call 999, without calling Gemini.

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/119921c5-ac75-4bcf-a1e0-9a9602c400aa" />
The figure shows a user asking a question in Malay. Medi4Care understands the Malay words and answers in Malay.
