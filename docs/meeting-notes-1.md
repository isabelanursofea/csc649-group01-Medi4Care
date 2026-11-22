# Meeting Notes 1: Project Kickoff

**Date:** 12 November 2026
**Attendees:** Isa (Project Leader), Nicol (Frontend), Teno (Backend), Eyva (Domain Specialist)

## Decisions

| Item | Decision |
|------|----------|
| Domain | Healthcare |
| Chatbot name | Medi4Care |
| Focus | Common illnesses only (see Scope below) |
| Target users | Everyday people |
| Reason for focus | A narrow scope helps stop users from diagnosing serious illness from general online sources. |
| Model | Google Gemini API (free tier) |
| Data method | Simple retrieval: find the closest question in the CSV, then give the matched answer to Gemini as context |
| Fallback | If there is no good match, show a "we don't have the materials" message and suggest seeing a doctor |
| Frontend | Gradio |
| Disclaimer | Information only, not medical advice. Shown in the UI and the README. |

## Scope

**In scope**
- Common illness coverage (cold, fever, migraine, stomach ache and diarrhea, sore throat, influenza)
- General healthcare information
- A custom Q&A dataset (30 question-and-answer pairs)
- A medical disclaimer (information only, not medical advice)
- Reliable information sources (MedlinePlus, WHO, PubMed)

**Out of scope**
- Medical diagnosis
- Prescriptions and medication advice
- Emergency medical services
- Illnesses that are not in the dataset
- Medical record management

## Roles and first tasks

| Member | GitHub | Role | First task | Issue |
|--------|--------|------|-----------|-------|
| Isa | isabelanursofea | Project Leader | Testing, documentation, README, test questions | #4 |
| Nicol | nicolemarsha | Frontend Developer | Gradio chat interface with disclaimer | #5 |
| Teno | CTeno24 | Backend / Model Integrator | Retrieval, Gemini integration, fallback | #6 |
| Eyva | eyvagreaty | Domain Specialist | Custom healthcare Q&A dataset (30+ pairs) | #7 |

## Working rules

- Every task is an Issue assigned to one person and tracked on the Project board.
- One branch per task, merged through a pull request.
- Every PR is reviewed by a teammate who did not write it.
- Clear commit messages. No API keys or model files in the repo.

## Internal deadlines

- 15 Nov: first dataset draft, backend started, UI started
- 22 Nov: parts connected, tests run, README done
- 29 Nov: demo recorded, slides done, repo Public, submitted

## GenAI use

Each member keeps a note of what they used GenAI for. Notes will be collected for the README and the FSKM declaration.
