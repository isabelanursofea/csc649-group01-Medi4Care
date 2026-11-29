"""Local checks on the user's text. They run without calling Gemini."""
import re

from src import prompts

# Words worth correcting, because a typo here could hide an emergency.
EMERGENCY_VOCABULARY = [
    "unconscious", "seizure", "fainted", "overdose", "poisoned",
    "breathing", "bleeding", "suicidal",
]


# A question counts as health-related if it contains any of these.
HEALTH_WORD_STARTS = (  # also matches longer forms, e.g. "infect" -> "infection"
    "health", "symptom", "disease", "infect", "virus", "viral", "bacteri",
    "medic", "doctor", "hospital", "clinic", "nurse", "pharmac", "treat",
    "diagnos", "vaccin", "fever", "cough", "sneez", "migraine", "headache",
    "diarrh", "vomit", "nause", "dizz", "allerg", "rash", "itch", "swell",
    "swollen", "cancer", "diabet", "asthma", "injur", "wound", "bleed",
    "stomach", "tummy", "throat", "influenza", "fatigue", "breath",
    "dehydrat", "pregnan", "depress", "anxi", "nutrition",
)
HEALTH_WORDS = {  # whole words only, so "pain" does not match "painting"
    "ill", "illness", "illnesses", "sick", "flu", "cold", "colds", "pain",
    "pains", "painful", "ache", "aches", "aching", "sore", "hurt", "hurts",
    "hurting", "burn", "burns", "burnt", "cramp", "cramps", "chill", "chills",
    "nose", "nasal", "runny", "stuffy", "ear", "ears", "eye", "eyes", "head",
    "neck", "back", "chest", "skin", "mouth", "tooth", "teeth", "leg", "legs",
    "arm", "arms", "foot", "feet", "knee", "body", "blood", "heart", "lung",
    "lungs", "liver", "kidney", "bone", "bones", "muscle", "joint", "stool",
    "urine", "pee", "poop", "motion", "discharge", "smelly", "sweat",
    "sweating", "tired", "weak", "sleep", "stress", "mental", "diet", "feel",
    "feels", "feeling", "unwell", "cure", "remedy", "fluids", "hygiene",
}
BOT_PHRASES = (  # questions about the chatbot itself
    "medi4care", "who are you", "what are you", "what can you do", "chatbot",
    "ai model", "your name",
)


def is_health_related(text):
    """True if the question is about health or about the chatbot."""
    lowered = text.lower()
    if any(phrase in lowered for phrase in BOT_PHRASES):
        return True
    words = re.findall(r"[a-z]+", lowered)
    return any(w in HEALTH_WORDS or w.startswith(HEALTH_WORD_STARTS) for w in words)


# Common Malay health words, swapped for English so the local checks and the
# dataset search understand them. Longer phrases come first.
MALAY_TERMS = [
    (r"sakit tekak", "sore throat"),
    (r"sakit kepala", "headache"),
    (r"sakit perut", "stomach ache"),
    (r"cirit[ -]?birit", "diarrhea"),
    (r"hidung tersumbat", "blocked nose"),
    # "what should I do?" in its common wordings, e.g. "apa patut saya buat"
    (r"apa (yang )?(patut|perlu|harus|boleh) ((saya|aku) )?(buat|lakukan)|"
     r"((saya|aku) )?(patut|perlu|harus|boleh|nak) (buat|lakukan) apa|"
     r"macam ?mana nak (rawat|ubati|hilangkan)",
     "how can i manage"),
    (r"apa itu", "what is"),
    (r"demam", "fever"),
    (r"batuk", "cough"),
    (r"sele?sema", "common cold"),
    (r"migrain", "migraine"),
    (r"muntah", "vomit"),
    (r"loya", "nausea"),
    (r"pening", "dizzy"),
    (r"bersin", "sneeze"),
    (r"punca", "causes"),
    (r"simptom|gejala", "symptoms"),
    (r"cegah", "prevent"),
    (r"doktor", "doctor"),
    (r"ubat", "medicine"),
    (r"sakit", "pain"),
]

# Illnesses the chatbot covers, used to understand follow-up questions.
TOPICS = [
    (r"migraines?", "migraine"),
    (r"sore throat", "sore throat"),
    (r"fever", "fever"),
    (r"influenza|flu", "influenza"),
    (r"common cold|cold", "common cold"),
    (r"diarrhea|diarrhoea|stomach ?ache|loose motion", "diarrhea"),
]
FOLLOW_UP_WORDS = (
    r"\b(relieve|causes?|caused|symptoms?|treat|treatment|prevent|manage|spread|"
    r"last|doctor|medicine|cure|avoid|triggers?|serious|contagious)\b"
)


# Asking for advice without saying what about, e.g. "what should i do?"
ADVICE_QUESTION = (
    r"\b(what (should|can|must|do) i (do|take)|what to do|"
    r"how (can|do) i (manage|feel better|stop))\b"
)
# The dataset question that gives advice for each illness. Influenza has none.
ADVICE_ENTRIES = {
    "common cold": "How can I relieve symptoms of a common cold?",
    "fever": "How can I manage a mild fever at home?",
    "migraine": "How can I relieve migraine symptoms?",
    "sore throat": "How can I relieve a sore throat at home?",
    "diarrhea": "How can I manage diarrhea at home?",
}


def translate_malay(text):
    """Replace known Malay health words with English ones."""
    result = text.lower()
    for pattern, english in MALAY_TERMS:
        result = re.sub(rf"\b(?:{pattern})\b", english, result)
    return result


def find_topic(text):
    """Return the first covered illness mentioned in the text, or None."""
    for pattern, topic in TOPICS:
        if re.search(rf"\b(?:{pattern})\b", text.lower()):
            return topic
    return None


def _user_messages(history):
    """The user's earlier messages from Gradio's history, oldest first."""
    messages = []
    for item in history or []:
        if not isinstance(item, dict) or item.get("role") != "user":
            continue
        content = item.get("content", "")
        if isinstance(content, list):  # Gradio 6 stores a list of parts
            content = " ".join(p.get("text", "") for p in content if isinstance(p, dict))
        messages.append(str(content))
    return messages


def resolve_follow_up(text, history):
    """Turn "How can I relieve it?" into a question that names the illness.

    Only applies when the question names no illness, looks like a follow-up,
    and one of the last three user messages mentioned an illness. A bare
    "what should I do?" can also follow a symptom, e.g. "I'm vomiting".
    """
    english = translate_malay(text)
    if find_topic(english):
        return text
    recent = _user_messages(history)[-3:]
    # No health word of its own, so it must be about something said earlier.
    if re.search(ADVICE_QUESTION, english) and not is_health_related(english):
        for earlier in reversed(recent):
            earlier_english = translate_malay(earlier)
            if is_health_related(earlier_english):
                topic = find_topic(earlier_english)
                if topic in ADVICE_ENTRIES:
                    return f"{text} ({ADVICE_ENTRIES[topic]})"
                return f"{earlier}. {text}"
        return text
    if not re.search(FOLLOW_UP_WORDS, english):
        return text
    for earlier in reversed(recent):
        topic = find_topic(translate_malay(earlier))
        if topic:
            rewritten, count = re.subn(r"\b(it|its|this|that|them)\b", topic, text,
                                       count=1, flags=re.IGNORECASE)
            return rewritten if count else f"{text} ({topic})"
    return text


def needs_general_advice(text):
    """True if it ends by asking what to do and the dataset has no advice entry."""
    english = translate_malay(text)
    return bool(re.search(ADVICE_QUESTION + r"( now| then| about it)?\W*$", english)
                and is_health_related(english)
                and find_topic(english) not in ADVICE_ENTRIES)


def edit_distance(a, b):
    """Number of typos between two words (insert, delete, replace or swap)."""
    rows = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        rows[i][0] = i
    for j in range(len(b) + 1):
        rows[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            rows[i][j] = min(rows[i - 1][j] + 1,         # missing letter
                             rows[i][j - 1] + 1,         # extra letter
                             rows[i - 1][j - 1] + cost)  # wrong letter
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                rows[i][j] = min(rows[i][j], rows[i - 2][j - 2] + 1)  # swapped
    return rows[-1][-1]


def _correct_word(match):
    word = match.group(0)
    for target in EMERGENCY_VOCABULARY:
        allowed = 2 if len(target) >= 9 else 1
        # Same first letter, so "conscious" and "painted" are left alone.
        if word[0] == target[0] and edit_distance(word, target) <= allowed:
            return target
    return word


def is_emergency(text):
    """True if the text contains an emergency phrase, allowing small typos."""
    lowered = text.lower().replace("’", "'")
    corrected = re.sub(r"[a-z]{6,}", _correct_word, lowered)
    return any(k in lowered or k in corrected for k in prompts.EMERGENCY_KEYWORDS)
