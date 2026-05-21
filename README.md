# Agentic AI Interviewer & Skill Assessment Platform

A production-grade system for automated resume screening, live AI interviews, and candidate evaluation using agentic AI with real-time video/audio processing and NLP intelligence.

## 🏗️ System Architecture

```mermaid
graph TB
    subgraph "Frontend Layer"
        F[Next.js Frontend<br/>WebRTC UI<br/>Interview Dashboard]
    end

    subgraph "API Gateway Layer"
        AG[API Gateway<br/>Request Routing]
    end

    subgraph "Microservices"
        AS[AI Service<br/>• ATS Screening<br/>• Question Generation<br/>• Answer Evaluation<br/>• Interview Orchestration]
        NS[Notification Service<br/>• Twilio SMS/WhatsApp<br/>• Email Notifications]
        VS[Video Service<br/>• WebRTC Streaming<br/>• Face Detection<br/>• Fraud Detection]
        AS2[Audio Service<br/>• Audio Analysis<br/>• Emotion Detection<br/>• Speech Recognition]
        AuS[Auth Service<br/>• JWT Authentication<br/>• User Management]
    end

    subgraph "AI/ML Layer"
        OAI[OpenAI LLM<br/>• GPT-4o for Questions<br/>• Embeddings for Similarity]
        CV[Computer Vision<br/>• OpenCV<br/>• MediaPipe]
        AL[Audio Processing<br/>• Librosa<br/>• Emotion Analysis]
    end

    subgraph "Data Layer"
        PG[(PostgreSQL<br/>• Candidates<br/>• Interviews<br/>• Results)]
        PN[(Pinecone Vector DB<br/>• Resume Embeddings<br/>• Job Descriptions<br/>• Answer Similarity)]
        RD[(Redis Cache<br/>• Session Data<br/>• Real-time State)]
    end

    subgraph "Infrastructure Layer"
        K[Kafka<br/>• Event Streaming]
        T[Twilio API<br/>• SMS/WhatsApp]
        S3[S3/Data Lake<br/>• Media Storage]
    end

    F --> AG
    AG --> AS
    AG --> NS
    AG --> VS
    AG --> AS2
    AG --> AuS

    AS --> OAI
    AS --> CV
    AS --> AL
    AS --> PN
    AS --> PG

    VS --> CV
    VS --> PN

    AS2 --> AL
    AS2 --> PN

    NS --> T
    NS --> PN

    AuS --> PG

    PG <--> RD
    PN <--> RD

    AS --> K
    NS --> K
    VS --> K
    AS2 --> K
```

### 🔑 Key Components

#### Frontend Layer
- **Next.js**: React-based UI with real-time video/audio
- **WebRTC**: P2P streaming for live interviews
- **Dashboard**: Candidate scores, ATS results, hiring recommendations

#### Microservices
- **AI Service**: Core orchestration, ATS screening, question generation
- **Notification Service**: Multi-channel notifications (SMS/WhatsApp/Email)
- **Video Service**: Face detection, fraud detection, streaming
- **Audio Service**: Speech analysis, emotion detection
- **Auth Service**: JWT authentication and user management

#### AI/ML Layer
- **OpenAI**: LLM for natural language processing and embeddings
- **Computer Vision**: Face detection, eye tracking, fraud detection
- **Audio Processing**: Pitch, tone, emotion analysis

#### Data Layer
- **PostgreSQL**: Relational data storage
- **Pinecone**: Vector similarity for ATS screening
- **Redis**: Caching and real-time state

#### Infrastructure
- **Kafka**: Event-driven architecture
- **Twilio**: Communication API
- **S3**: Media storage and data lake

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