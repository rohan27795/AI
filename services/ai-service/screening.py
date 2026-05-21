"""ATS screening utilities using Pinecone embeddings."""
from typing import Dict, Any
import numpy as np

# These will be initialized at runtime
_openai_client = None
_pinecone = None
_index = None


def init(screening_cfg: Dict[str, Any]) -> None:
    """
    Initialize ATS screening components.
    Args:
        screening_cfg: dict with keys:
            - openai_api_key (str)
            - pinecone_api_key (str)
            - pinecone_environment (str)
            - pinecone_index_name (str)
    """
    global _openai_client, _pinecone, _index

    from openai import OpenAI
    import pinecone

    _openai_client = OpenAI(api_key=screening_cfg["openai_api_key"])
    pinecone.init(
        api_key=screening_cfg["pinecone_api_key"],
        environment=screening_cfg["pinecone_environment"],
    )
    _pinecone = pinecone
    _index = _pinecone.Index(screening_cfg["pinecone_index_name"])


def get_embedding(text: str) -> list:
    """Generate embedding for given text."""
    response = _openai_client.embeddings.create(
        input=text,
        model="text-embedding-ada-002",
    )
    return response.data[0].embedding


def compute_cosine_similarity(vec1: list, vec2: list) -> float:
    """Compute cosine similarity between two vectors."""
    vec1_np = np.array(vec1)
    vec2_np = np.array(vec2)
    dot_product = np.dot(vec1_np, vec2_np)
    norm_product = np.linalg.norm(vec1_np) * np.linalg.norm(vec2_np)
    return float(dot_product / norm_product)


def perform_screening(candidate_resume_text: str, job_description_text: str) -> Dict[str, Any]:
    """
    Perform ATS screening by comparing resume vs job description embeddings.
    Returns decision dict with score, pass flag, and metadata.
    """
    # 1. Generate embeddings
    resume_embedding = get_embedding(candidate_resume_text)
    jd_embedding = get_embedding(job_description_text)

    # 2. Compute similarity
    similarity = compute_cosine_similarity(resume_embedding, jd_embedding)

    # 3. Determine pass/fail
    passes = similarity >= 0.8  # 80% similarity threshold

    # 4. Return result
    return {
        "candidate_resume_text": candidate_resume_text,
        "job_description_text": job_description_text,
        "similarity_score": round(similarity, 4),
        "passes_threshold": passes,
        "threshold": 0.8,
    }