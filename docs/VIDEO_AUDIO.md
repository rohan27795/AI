# Video & Audio Processing

## Video Service
- WebRTC for real-time video streaming
- OpenCV for face detection
- MediaPipe for face landmarks and eye tracking
- Fraud detection: multiple faces, candidate absence

## Audio Service
- WebRTC for real-time audio streaming
- Librosa for audio analysis
- Detect: pitch, tone, emotion, speech rate
- Use PyTorch for advanced emotion detection

## Implementation Notes
- Run inference in separate thread/process to avoid blocking
- Store frames/audio in Redis for real-time analysis
- Publish events to Kafka for async processing