# Setup Instructions

## Prerequisites
- Docker & Docker Compose
- Python 3.11+
- Node.js 18+ (for frontend)
- OpenAI API key
- Pinecone API key
- Twilio account SID and auth token

## Quick Start

1. Copy `.env.example` to each service's `.env` and configure
2. Run `docker-compose up -d` to start services
3. Access the platform at `http://localhost:3000`

## Configuration

Each service has its own `.env` file:
- `OPENAI_API_KEY`
- `POSTGRES_URL`
- `REDIS_URL`
- `KAFKA_BROKER`
- `PINECONE_API_KEY`
- `TWILIO_*` credentials
- `JWT_SECRET`

## Development

```bash
# Start all services
docker-compose up -d

# Run tests
docker-compose exec auth-service pytest tests/

# View logs
docker-compose logs -f auth-service
```

## Frontend

```bash
cd frontend
npm install
npm run dev
```