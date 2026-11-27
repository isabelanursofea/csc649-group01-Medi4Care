"""Local checks on the user's text. They run without calling Gemini."""
import re

from src import prompts

# Words worth correcting, because a typo here could hide an emergency.
EMERGENCY_VOCABULARY = [
    "unconscious", "seizure", "fainted", "overdose", "poisoned",
    "breathing", "bleeding", "suicidal",
]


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
