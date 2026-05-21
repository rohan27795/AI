# Fraud Detection System

## Indicators
- Multiple faces detected in video frame
- Candidate absence for extended period
- Face not visible during answer
- Different face appearance mid-interview

## Implementation
- OpenCV for face detection in video-service
- MediaPipe for face landmarks
- Compare face embeddings across frames
- Alert if mismatch detected

## Response
- Mark interview as potentially fraudulent
- Flag for manual review
- Log incident