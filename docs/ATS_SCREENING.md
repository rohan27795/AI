# ATS Screening Process

## Flow

1. Parse resume and convert to text
2. Parse job description
3. Generate embeddings for both using OpenAI embeddings
4. Store embeddings in Pinecone vector database
5. Compute similarity score
6. If score >= 80%, shortlist candidate
7. Notify candidate via Twilio

## Implementation

```python
from openai import OpenAI
from pinecone import Pinecone

client = OpenAI()
pc = Pinecone(api_key="PINECONE_API_KEY")

# Generate embeddings
def get_embedding(text):
    response = client.embeddings.create(input=text, model="text-embedding-ada-002")
    return response.data[0].embedding

# Compare
def calculate_similarity(emb1, emb2):
    # cosine similarity
    import numpy as np
    return np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
```

## Scoring

- ATS Score = cosine_similarity * 100
- Threshold: 80%
- Shortlisted candidates receive interview invitation via SMS/WhatsApp/Email