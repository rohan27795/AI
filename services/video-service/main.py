from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import uvicorn

load_dotenv()

app = FastAPI(title="Video Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class VideoStreamRequest(BaseModel):
    interview_id: str
    candidate_id: str

class VideoAnalysisResponse(BaseModel):
    interview_id: str
    faces_detected: int
    is_fraudulent: bool
    confidence: float

@app.post("/video/stream", response_model=VideoAnalysisResponse)
async def start_video_stream(req: VideoStreamRequest):
    # TODO: WebRTC handling, OpenCV face detection
    return VideoAnalysisResponse(
        interview_id=req.interview_id,
        faces_detected=1,
        is_fraudulent=False,
        confidence=0.95
    )

@app.post("/video/analyze")
async def analyze_video(frame_data: bytes):
    # TODO: process frame with OpenCV/MediaPipe
    return {"status": "analyzed", "fraud_score": 0.0}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)