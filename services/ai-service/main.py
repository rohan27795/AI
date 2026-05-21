from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import uvicorn
import asyncio
from screening import init, perform_screening
from notification_client import NotificationClient

load_dotenv()

app = FastAPI(title="AI Service", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize ATS screening and notification client at startup
notification_client = NotificationClient()

@app.on_event("startup")
async def startup_event():
    # Initialize screening with configuration from environment
    screening_config = {
        "openai_api_key": os.getenv("OPENAI_API_KEY"),
        "pinecone_api_key": os.getenv("PINECONE_API_KEY"),
        "pinecone_environment": "us-west1-gcp",
        "pinecone_index_name": "ats-screening",
    }
    init(screening_config)

# Pydantic models
class InterviewRequest(BaseModel):
    candidate_id: str
    job_id: str
    resume_text: str
    job_description: str

class ATSRequest(BaseModel):
    candidate_id: str
    resume_text: str
    job_description: str
    phone: str | None = None
    email: str | None = None

class InterviewResponse(BaseModel):
    interview_id: str
    status: str
    next_question: str | None = None

class ATSResponse(BaseModel):
    candidate_id: str
    passes_threshold: bool
    similarity_score: float
    threshold: float
    message: str
    notification_sent: bool | None = None

@app.post("/ats/screen", response_model=ATSResponse)
async def ats_screen(request: ATSRequest):
    """Perform ATS screening and optionally send notification."""
    result = perform_screening(request.resume_text, request.job_description)

    message = "Candidate passes ATS screening" if result["passes_threshold"] else "Candidate fails ATS screening"

    notification_sent = None
    if result["passes_threshold"] and (request.phone or request.email):
        try:
            # Trigger notification
            notification_payload = {
                "candidate_id": request.candidate_id,
                "candidate_phone": request.phone or "",
                "candidate_email": request.email or "",
                "candidate_whatsapp": "",
                "message_type": "interview_invite",
                "content": f"Congratulations! You've passed ATS screening with {result['similarity_score']:.1%} match. An interview invitation will follow."
            }
            notification_sent = True
            await notification_client.send_notification(notification_payload)
        except Exception as e:
            notification_sent = False
            print(f"Notification error: {e}")

    return ATSResponse(
        candidate_id=request.candidate_id,
        passes_threshold=result["passes_threshold"],
        similarity_score=result["similarity_score"],
        threshold=result["threshold"],
        message=message,
        notification_sent=notification_sent,
    )

@app.post("/interview/start", response_model=InterviewResponse)
async def start_interview(req: InterviewRequest):
    # TODO: ATS check first, then interview
    return InterviewResponse(interview_id="tmp-123", status="started", next_question="Tell me about yourself.")

@app.post("/interview/answer", response_model=InterviewResponse)
async def answer_question(interview_id: str, answer: str):
    # TODO: evaluate answer, store, decide next question or finish
    return InterviewResponse(interview_id=interview_id, status="in_progress", next_question=None)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)