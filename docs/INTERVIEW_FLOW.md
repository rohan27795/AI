# AI Interview Flow

## Phases

### 1. Preparation
- Load candidate resume
- Load job description
- Retrieve interview history from vector DB

### 2. Question Generation
- Generate context-aware questions using OpenAI
- Store in Pinecone for adaptive questioning

### 3. Interview Execution
- Stream video via WebRTC (video-service)
- Stream audio via WebRTC (audio-service)
- AI asks question (text-to-speech or text)
- Candidate responds

### 4. Real-Time Analysis
- Video: Face detection, eye tracking, fraud detection
- Audio: Emotion, pitch, tone, speech rate
- NLP: Answer relevance, semantic similarity

### 5. Evaluation
- Compute ATS score from answers
- Fraud detection flags
- Generate feedback

### 6. Completion
- Store results in PostgreSQL
- Update Pinecone with candidate answers
- Generate final hiring recommendation
- Send notification with results

## Agent Loop

Observe → Retrieve → Think → Act → Evaluate → Store → Repeat