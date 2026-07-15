# Real-Time Hand Gesture Recognition

A real-time computer vision project that detects and tracks hand landmarks from a webcam using Python, OpenCV, and MediaPipe.

This project is part of my journey into computer vision and deep learning. Rather than only using existing frameworks, my goal is to understand the underlying algorithms and eventually build my own hand detection and gesture recognition models from scratch.

## Features
- Real-time webcam capture
- Hand detection using MediaPipe Hands
- 21-point hand landmark detection
- Real-time landmark visualization
- Image processing using OpenCV
- Organized project structure using Git and GitHub

## Tech Stack
- Python 3.11
- OpenCV
- MediaPipe
- NumPy
- Git

## Project Structure
```text
realtime-hand-gesture-recognition/
│
├── src/
│   ├── flipimage.py
│   └── gesture.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation
Clone the repository

```bash
git clone https://github.com/Astu-oss/realtime-hand-gesture-recognition.git
```
Move into the project folder
```bash
cd realtime-hand-gesture-recognition
```
Create a virtual environment
```bash
python -m venv .venv
```
Activate it (Windows)
```powershell
.venv\Scripts\activate
```
Install dependencies
```bash
pip install -r requirements.txt
```
Run the project
```bash
python src/gesture.py
```

## How It Works
The application follows the following computer vision pipeline:
```text
Webcam
   │
   ▼
OpenCV Frame Capture
   │
   ▼
MediaPipe Palm Detection
   │
   ▼
Hand Landmark Estimation
   │
   ▼
21 Hand Landmarks
   │
   ▼
Landmark Visualization
```

## Current Status
Webcam integration (Completed)
Real-time hand landmark detection (Completed)
Landmark visualization (Completed)
Gesture recognition (In Development)
Custom AI-based hand detection (Future Goal)

## Learning Goals
This repository is also a learning project.
Current areas of study include:
- Computer Vision fundamentals
- Image processing
- MediaPipe pipeline
- Geometric landmark analysis
- Machine Learning
- Convolutional Neural Networks (CNNs)
- Building custom hand detection models

The long-term objective is to progressively replace framework-based components with models developed from scratch as I gain a deeper understanding of computer vision and deep learning.

## Future Improvements
- Detect custom hand gestures
- Virtual mouse control
- Gesture-based system control
- Train a custom hand detector
- Build a gesture classifier using deep learning

## Author
Astu Vats
B.Tech Electronics and Communication Engineering (ECE)
Interested in Computer Vision, Artificial Intelligence, and Deep Learning.
GitHub: https://github.com/Astu-oss