"""Simple retrieval: find the dataset questions closest to the user's question."""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.config import DATASET_PATH, MIN_SCORE, TOP_K


class Retriever:
    def __init__(self, path=DATASET_PATH):
        # utf-8-sig strips the BOM that Excel adds to the CSV
        df = pd.read_csv(path, encoding="utf-8-sig")
        df["Question"] = df["Question"].str.strip()
        self.df = df
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform(df["Question"] + " " + df["Question"] + " " + df["Answer"])

    def search(self, query, top_k=TOP_K):
        """Return up to top_k dicts (question, answer, score), best first."""
        scores = cosine_similarity(self.vectorizer.transform([query]), self.matrix)[0]
        best = scores.argsort()[::-1][:top_k]
        return [
            {
                "question": self.df.iloc[i]["Question"],
                "answer": self.df.iloc[i]["Answer"],
                "score": float(scores[i]),
            }
            for i in best
        ]

    def is_relevant(self, results):
        return bool(results) and results[0]["score"] >= MIN_SCORE
