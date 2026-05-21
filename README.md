# Agentic AI Interviewer & Skill Assessment Platform

A production-grade system for automated resume screening, live AI interviews, and candidate evaluation using agentic AI with real-time video/audio processing and NLP intelligence.

## Architecture Overview

- **Frontend**: Next.js with WebRTC for real-time video/audio
- **Backend**: FastAPI microservices (auth, ai, notification, video, audio)
- **AI Layer**: OpenAI LLM with Computer Vision (OpenCV, MediaPipe), Audio ML (Librosa)
- **Streaming**: Kafka for event-driven architecture
- **Databases**: PostgreSQL + Pinecone (vector) + Redis
- **Notifications**: Twilio (SMS/WhatsApp/Email)
- **Infrastructure**: Docker + Kubernetes

## Services

- `auth-service`: Authentication and JWT management
- `ai-service`: Core AI logic and interview orchestration
- `notification-service`: Twilio integration for candidate notifications
- `video-service`: WebRTC streaming and computer vision processing
- `audio-service`: Audio analysis and speech recognition

## Quick Start

1. Copy `.env.example` to each service's `.env` and configure
2. Run `docker-compose up -d` to start all services
3. Access the application at `http://localhost:3000`

## ATS Screening Flow

1. Parse resume and job description
2. Convert embeddings using Pinecone
3. Calculate similarity score (≥ 80% = shortlisted)
4. Notify candidates via Twilio

## AI Interview Flow

1. Generate context-aware questions
2. Conduct live interview with real-time analysis
3. Evaluate responses using semantic similarity
4. Generate final hiring recommendation

## Environment Variables

Each service requires environment variables defined in `.env`:

```env
OPENAI_API_KEY=your_openai_key
POSTGRES_URL=your_postgres_url
REDIS_URL=your_redis_url
KAFKA_BROKER=your_kafka_broker
PINECONE_API_KEY=your_pinecone_key
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
JWT_SECRET=your_jwt_secret
```

## Development

See individual service directories for development setup.

## Deployment

- Use Docker for local development
- Kubernetes manifests in `/k8s` for production
- CI/CD via GitHub Actions