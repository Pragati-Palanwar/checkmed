from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("paraphrase-MiniLM-L3-v2")

def real_embedding(text: str):
    vec = model.encode(text, normalize_embeddings=True)
    return vec
