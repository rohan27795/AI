from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import uvicorn

load_dotenv()

app = FastAPI(title="Notification Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class NotificationRequest(BaseModel):
    candidate_id: str
    candidate_phone: str
    candidate_email: str
    candidate_whatsapp: str
    message_type: str  # "interview_invite", "reminder", "status_update"
    content: str

@app.post("/notify/send")
async def send_notification(req: NotificationRequest):
    # TODO: integrate with Twilio
    return {"status": "sent", "candidate_id": req.candidate_id}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)