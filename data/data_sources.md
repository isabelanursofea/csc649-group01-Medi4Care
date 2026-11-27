# Healthcare Dataset Sources

## 1. Introduction

This document lists the healthcare references used to prepare and validate the custom question-and-answer dataset for the domain-specific healthcare chatbot.

The dataset covers six selected common illnesses and contains 40 illness-related question-and-answer pairs, along with one additional question-and-answer pair introducing the Medi4Care chatbot.

## 2. Healthcare Topics and References

### 2.1 Common Cold

- **Source:** MedlinePlus
- **Article:** Common Cold
- **URL:** https://medlineplus.gov/ency/article/000678.htm
- **Information:** Symptoms, causes, transmission, prevention, general care and the use of antibiotics for the common cold.

### 2.2 Fever

- **Source:** MedlinePlus
- **Article:** Fever
- **URL:** https://medlineplus.gov/ency/article/003090.htm
- **Information:** Causes of fever, body temperature, fever management and warning signs that require medical attention.

- **Source:** MedlinePlus
- **Article:** When Your Baby or Infant Has a Fever
- **URL:** https://medlineplus.gov/ency/patientinstructions/000319.htm
- **Information:** Fever guidance for babies and infants, including temperature thresholds and when to seek medical attention.

### 2.3 Migraine

- **Source:** MedlinePlus
- **Article:** Migraine
- **URL:** https://medlineplus.gov/migraine.html
- **Information:** Migraine symptoms, possible triggers and general information about migraine.

- **Source:** MedlinePlus
- **Article:** Managing Migraines at Home
- **URL:** https://medlineplus.gov/ency/patientinstructions/000420.htm
- **Information:** Migraine self-management, possible triggers, headache diaries, migraine aura and warning signs that require medical attention.

### 2.4 Stomach Ache and Diarrhea

- **Source:** MedlinePlus
- **Article:** Abdominal Pain
- **URL:** https://medlineplus.gov/ency/article/003120.htm
- **Information:** Common causes of abdominal pain and warning signs that may require medical attention.

- **Source:** MedlinePlus
- **Article:** Diarrhea
- **URL:** https://medlineplus.gov/diarrhea.html
- **Information:** Causes, symptoms, dehydration and when to seek medical attention for diarrhea.

- **Source:** MedlinePlus
- **Article:** When You Have Diarrhea
- **URL:** https://medlineplus.gov/ency/patientinstructions/000121.htm
- **Information:** Diarrhea management, hydration, oral rehydration and general self-care.

- **Source:** PubMed
- **Article:** Acute Diarrhea in Adults (2022)
- **URL:** https://pubmed.ncbi.nlm.nih.gov/35839362/
- **Information:** Causes, dehydration assessment and management of acute diarrhea.

- **Source:** World Health Organization (WHO)
- **Article:** Five Keys to Safer Food
- **URL:** https://www.who.int/activities/promoting-safe-food-handling/five-key-to-safer-food
- **Information:** Food hygiene, food preparation, thorough cooking and the use of safe water to reduce the risk of foodborne illnesses.

### 2.5 Sore Throat

- **Source:** MedlinePlus
- **Article:** Pharyngitis - Sore Throat
- **URL:** https://medlineplus.gov/ency/article/000655.htm
- **Information:** Causes, symptoms, general care and warning signs associated with sore throat.

### 2.6 Influenza (Flu)

- **Source:** World Health Organization (WHO)
- **Article:** Influenza (Seasonal)
- **URL:** https://www.who.int/news-room/fact-sheets/detail/influenza-%28seasonal%29
- **Information:** Influenza symptoms, transmission, prevention and high-risk groups.

- **Source:** MedlinePlus
- **Article:** Flu
- **URL:** https://medlineplus.gov/ency/article/000080.htm
- **Information:** Influenza causes, symptoms, complications and prevention.

- **Source:** Centers for Disease Control and Prevention (CDC)
- **Article:** Healthy Habits to Prevent Flu
- **URL:** https://www.cdc.gov/flu/prevention/actions-prevent-flu.html
- **Information:** Influenza prevention, hand hygiene, covering coughs and sneezes, avoiding close contact with sick individuals and staying home when sick.

## 3. Dataset Information

**Dataset filename:** healthcare_qa.csv

**Dataset format:** CSV (Comma-Separated Values)

**Columns:**
- Question
- Answer

**Number of illness-related question-and-answer pairs:** 40

**Additional chatbot introduction pair:** 1

**Total number of data rows (excluding header):** 41

### 3.1 Distribution of Question-and-Answer Pairs

| Healthcare Topic | Number of Pairs |
|---|---:|
| Common Cold | 7 |
| Fever | 6 |
| Migraine | 7 |
| Stomach Ache and Diarrhea | 7 |
| Sore Throat | 6 |
| Influenza (Flu) | 7 |
| **Total Illness-Related Pairs** | **40** |

The dataset also contains one additional question-and-answer pair introducing the Medi4Care chatbot.

## 4. Purpose of References

These references provide reliable healthcare information to support the preparation and validation of the chatbot's responses. The sources are used to ensure that the dataset contains understandable, relevant and evidence-based information about the six selected common illnesses.

## 5. Disclaimer

The healthcare chatbot is developed for general health information and awareness purposes only. Its responses do not replace professional medical advice, diagnosis or treatment. Users should consult qualified healthcare professionals when necessary.
