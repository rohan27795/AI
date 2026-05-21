# Architecture Overview

## Microservices

### auth-service
Handles authentication via JWT. Manages user login and provides JWT tokens for other services.

### ai-service
Core AI logic. Orchestrates interviews, generates questions, evaluates answers using Pinecone semantic similarity.

### notification-service
Sends notifications via Twilio (SMS/WhatsApp/Email) to candidates.

### video-service
Handles WebRTC video streaming, face detection, fraud detection via OpenCV/MediaPipe.

### audio-service
Handles WebRTC audio streaming, emotion/tone analysis via Librosa.

## Data Flow

1. Resume parsed → embeddings stored in Pinecone
2. Job Description → embeddings stored in Pinecone
3. ATS screening compares embeddings → score >= 80%
4. Shortlisted candidates notified via Twilio
5. AI interview conducted with real-time video/audio analysis
6. Results stored and final recommendation generated

## Event-Driven Architecture

Kafka topics:
- candidate.screening
- interview.started
- interview.answered
- interview.completed
- notification.sent