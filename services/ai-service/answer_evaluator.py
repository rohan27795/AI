"""Simple answer evaluation using OpenAI embeddings and cosine similarity."""
import numpy as np
from openai import OpenAI
import os

_client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def get_embedding(text: str) -> list:
    response = _client.embeddings.create(
        input=text,
        model="text-embedding-ada-002",
    )
    return response.data[0].embedding

def cosine_similarity(a: list, b: list) -> float:
    a_arr = np.array(a)
    b_arr = np.array(b)
    return float(np.dot(a_arr, b_arr) / (np.linalg.norm(a_arr) * np.linalg.norm(b_arr)))

def evaluate_answer(candidate_answer: str, reference_answer: str) -> float:
    """Return similarity score between 0 and 1."""
    emb_candidate = get_embedding(candidate_answer)
    emb_ref = get_embedding(reference_answer)
    return cosine_similarity(emb_candidate, emb_ref)