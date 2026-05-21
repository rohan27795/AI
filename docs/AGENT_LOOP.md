# Agentic AI Loop

## Cycle
1. **Observe**: Gather video, audio, text data
2. **Retrieve**: Query Pinecone for context
3. **Think**: Process with OpenAI LLM
4. **Act**: Ask question or provide feedback
5. **Evaluate**: Score answer, detect fraud
6. **Store**: Save results to PostgreSQL & Pinecone
7. **Repeat**: Adaptive questioning loop

## Memory
- Short-term: Interview state in Redis
- Long-term: Candidate data in PostgreSQL
- Semantic: Embeddings in Pinecone