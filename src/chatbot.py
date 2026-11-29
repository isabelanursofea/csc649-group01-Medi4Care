"""Main backend entry point: get_response(message, history) -> str."""
import logging
import re
import time

from google import genai
from google.genai import types

from src import prompts
from src.config import GEMINI_API_KEY, MODEL_NAME, TEMPERATURE
from src.retrieval import Retriever
from src.text_checks import (fix_spelling, is_emergency, is_health_related,
                             needs_general_advice, resolve_follow_up,
                             translate_malay)

logger = logging.getLogger(__name__)
MAX_RETRIES = 2

_retriever = Retriever()
_client = genai.Client(
    api_key=GEMINI_API_KEY,
    http_options=types.HttpOptions(timeout=15000),  # ms: never hang the chat
) if GEMINI_API_KEY else None


def _general_answer(text):
    """Question not covered by the dataset: let Gemini answer from its own knowledge."""
    if _client is None:
        return prompts.AI_DOWN_NOTICE + "\n\n" + prompts.NO_MATERIALS_MESSAGE, "gemini-down"
    for attempt in range(MAX_RETRIES):
        try:
            reply = _client.models.generate_content(
                model=MODEL_NAME,
                contents=text,
                config=types.GenerateContentConfig(
                    system_instruction=prompts.GENERAL_SYSTEM_PROMPT,
                    temperature=TEMPERATURE,
                ),
            )
            answer = reply.text.strip()
            if prompts.OFF_TOPIC_MARKER in answer:
                return prompts.OFF_TOPIC_MESSAGE, "off-topic"
            full = answer + "\n\n" + prompts.OUT_OF_SCOPE_ADVICE + " " + prompts.DISCLAIMER
            return full, "gemini-general"
        except Exception as e:
            logger.warning("Gemini general call failed (attempt %d/%d): %s",
                           attempt + 1, MAX_RETRIES, str(e)[:200])
            time.sleep(2 ** attempt)
    return prompts.AI_DOWN_NOTICE + "\n\n" + prompts.NO_MATERIALS_MESSAGE, "gemini-down"


def _dataset_fallback(results):
    """Gemini is unavailable: say so, then show the closest dataset answer."""
    parts = [prompts.DATASET_FALLBACK_NOTICE, results[0]["answer"], prompts.DISCLAIMER]
    return "\n\n".join(parts), "dataset-fallback"


def _clean(text):
    """Lower case, without punctuation or extra spaces."""
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", "", text.lower())).strip()


def _empathy(text):
    """Return a caring reply if the whole message is about how the user feels."""
    cleaned = _clean(text)
    for pattern, reply in prompts.EMPATHY:
        if re.fullmatch(pattern, cleaned):
            return reply
    return None


def _small_talk(text):
    """Return a friendly reply if the whole message is a greeting, thanks or goodbye."""
    cleaned = _clean(text)
    for pattern, reply in prompts.SMALL_TALK:
        if re.fullmatch(pattern, cleaned):
            return reply
    return _name_introduction(cleaned)


def _name_introduction(cleaned):
    """Greet the user by name if the message only introduces them."""
    match = re.fullmatch(prompts.NAME_INTRO, cleaned)
    if not match:
        return None
    name = match["name"]
    if (prompts.NOT_NAME_WORDS.intersection(name.split())
            or is_health_related(translate_malay(name))):
        return None  # e.g. "my name is Isa and I have a fever"
    greeting = "Hello!"
    if match["greeting"]:  # answer with the matching greeting
        greeting = next(
            (reply for pattern, reply in prompts.GREETINGS
             if re.fullmatch(pattern + prompts.GREETING_ENDING, match["greeting"])),
            None,
        )
        if greeting is None:
            return None
    return prompts.NAME_REPLY.format(greeting=greeting.rstrip("!"), name=name.title())


def answer_with_source(message, history=None):
    """Return (reply, source). source: gemini | gemini-general | small-talk | empathy | off-topic | gemini-down | dataset-fallback | emergency | no-materials | empty."""
    text = (message or "").strip()
    if not text:
        return "Please type a health question.", "empty"

    fixed = fix_spelling(text)  # "i hav a feva" -> "i have a fever"
    if is_emergency(text) or is_emergency(fixed):
        return prompts.EMERGENCY_MESSAGE, "emergency"

    small_talk = _small_talk(text) or _small_talk(fixed)
    if small_talk:
        return small_talk, "small-talk"

    empathy = _empathy(fixed)
    if empathy:
        return empathy, "empathy"

    question = resolve_follow_up(fixed, history)  # "relieve it" -> "relieve migraine"
    search_text = translate_malay(question)

    if not is_health_related(search_text):  # unrelated: reply without calling Gemini
        return prompts.OFF_TOPIC_MESSAGE, "off-topic"

    results = _retriever.search(search_text)
    if needs_general_advice(question) or not _retriever.is_relevant(results):
        return _general_answer(question)

    if _client is None:  # no API key: fall back to the best dataset answer
        return _dataset_fallback(results)

    for attempt in range(MAX_RETRIES):
        try:
            reply = _client.models.generate_content(
                model=MODEL_NAME,
                contents=prompts.build_user_prompt(question, results),
                config=types.GenerateContentConfig(
                    system_instruction=prompts.SYSTEM_PROMPT,
                    temperature=TEMPERATURE,
                ),
            )
            return reply.text, "gemini"
        except Exception as e:
            logger.warning("Gemini call failed (attempt %d/%d): %s",
                           attempt + 1, MAX_RETRIES, str(e)[:200])
            time.sleep(2 ** attempt)  # 1s, 2s, 4s

    return _dataset_fallback(results)


def get_response(message, history=None):
    """Used by the frontend: returns only the reply text."""
    return answer_with_source(message, history)[0]


if __name__ == "__main__":  # quick manual test: python -m src.chatbot
    logging.basicConfig(level=logging.WARNING)
    chat_history = []
    while True:
        q = input("You: ")
        if q.lower() in {"quit", "exit"}:
            break
        reply, source = answer_with_source(q, chat_history)
        chat_history += [{"role": "user", "content": q},
                         {"role": "assistant", "content": reply}]
        print(f"Bot [{source}]:", reply, "\n")
