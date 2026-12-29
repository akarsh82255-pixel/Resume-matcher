"""Scoring logic for the resume and job description matcher."""
import re
from functools import lru_cache

SKILLS = [
    "python", "java", "c++", "javascript", "sql", "git", "docker", "linux",
    "machine learning", "deep learning", "nlp", "computer vision",
    "data analysis", "statistics", "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch", "flask", "streamlit", "aws",
    "power bi", "excel", "communication", "teamwork",
]


def find_skills(text):
    """Return the known skills mentioned in the text."""
    text = " ".join(text.lower().split())
    return {
        s for s in SKILLS
        if re.search(rf"(?<![\w+]){re.escape(s)}(?![\w+])", text)
    }


@lru_cache(maxsize=1)
def load_model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer("all-MiniLM-L6-v2")


def similarity(resume, job):
    """Cosine similarity of the two texts (the model reads only the start of long text)."""
    a, b = load_model().encode([resume, job], normalize_embeddings=True)
    return float(a @ b)


def compare_skills(resume, job):
    have, need = find_skills(resume), find_skills(job)
    return sorted(have & need), sorted(need - have)
