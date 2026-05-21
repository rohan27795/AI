# Vector Database (Pinecone)

## Purpose
- Store resume embeddings
- Store job description embeddings
- Store candidate answers
- Store question bank
- Enable semantic search and similarity matching

## Flow

1. Parse text → generate embeddings via OpenAI
2. Upsert into Pinecone index
3. Query for similarity scores
4. Use for ATS screening and answer evaluation

## Index Structure

```python
index = pc.Index("ai-interviewer")

# Upsert
def upsert_embedding(id, text):
    embedding = get_embedding(text)
    index.upsert([{
        "id": id,
        "values": embedding,
        "metadata": {"text": text}
    }])

# Query
def query_similarity(query_text, top_k=5):
    query_embedding = get_embedding(query_text)
    results = index.query(vector=query_embedding, top_k=top_k)
    return results
```

## Use Cases
- ATS scoring: similarity between resume and JD
- Answer evaluation: similarity between candidate answer and expected answer
- Adaptive questioning: retrieve similar past questions