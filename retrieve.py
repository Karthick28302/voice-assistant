from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

text = Path(__file__).with_name("notes.txt").read_text(encoding="utf-8")
notes = [line.strip() for line in text.splitlines() if line.strip()]

vectorizer = TfidfVectorizer(stop_words="english")
note_vectors = vectorizer.fit_transform(notes)


def retrieve(question: str, top_k: int = 2) -> str:
    scores = cosine_similarity(vectorizer.transform([question]), note_vectors)[0]
    best = scores.argsort()[::-1][:top_k]
    return "\n".join(notes[i] for i in best if scores[i] > 0)