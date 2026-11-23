"""Central settings for the Medi4Care backend."""
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = ROOT / "data" / "healthcare_qa.csv"

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
MODEL_NAME = "gemini-3.1-flash-lite"
TEMPERATURE = 0.2

TOP_K = 3                 # how many Q&A pairs to inject as context
MIN_SCORE = 0.12          # below this similarity, treat question as out of scope
