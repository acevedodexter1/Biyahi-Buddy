# Biyahe Buddy 🚗

**Biyahe Buddy** is a real-time driver drowsiness detection system using Python, OpenCV, and MediaPipe.
Monitors eye aspect ratio (EAR) in real-time and triggers an alert when
drowsiness is detected.

## Demo
![Demo GIF](assets/demo.gif)

## Features
- Real-time eye tracking using MediaPipe Face Landmarker
- Eye Aspect Ratio (EAR) algorithm for drowsiness detection
- Instant audio alert with automatic stop when driver is alert
- Live dashboard for EAR, face visibility, lighting, sound, and session stats
- Startup checks for the model, webcam, and alert audio
- CSV event log and session summary in `logs/`
- Lightweight — runs on low-spec hardware

## Tech Stack
- Python 3.13
- OpenCV
- MediaPipe
- Pygame
- NumPy

## Installation

1. Clone the repository
```bash
git clone https://github.com/harshraj-labs/DrowsyGuard.git
cd DrowsyGuard
```

2. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Download the MediaPipe face landmark model
```bash
mkdir models
```
Then download [face_landmarker.task](https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task) and place it inside the `models/` folder.

## Usage

```bash
python main.py
```
- App opens your webcam automatically
- Keep your face visible to the camera
- Startup diagnostics check the webcam, model, and alert sound
- Close your eyes for ~1 second → alarm triggers
- Open your eyes → alarm stops
- Face-loss and low-light warnings appear in the dashboard
- Session events and a summary are saved under `logs/`
- Press `Q` to quit

### Try the live camera in Google Colab

Open [DrowsyGuard_Colab.ipynb](./DrowsyGuard_Colab.ipynb) in Google Colab and run the cells from top to bottom. Approve the browser's webcam permission, click **Enable alarm sound**, and use **Stop camera** to end the session. Colab processes webcam frames in its remote runtime, so performance and alert latency depend on your connection and runtime.

## Project Structure
```text
DrowsyGuard/
├── assets/
│   └── sound.wav        # Drowsiness alert sound
├── models/
│   └── face_landmarker.task  # MediaPipe model
├── logs/                # Created automatically for session CSV logs
├── DrowsyGuard_Colab.ipynb  # Colab video-processing notebook
├── main.py              # Entry point
├── detector.py          # EAR logic + MediaPipe
├── alert.py             # Alarm system
├── session_log.py       # Session event log and summary
├── utils.py             # Visual overlay
└── requirements.txt
```

## How It Works
1. Webcam captures live video feed
2. MediaPipe detects 468 facial landmarks per frame
3. Eye Aspect Ratio (EAR) calculated from 6 points around each eye
4. If EAR drops below 0.25 for 20 consecutive frames → drowsy
5. Alarm triggers instantly, stops when driver is alert again

## License
MIT License — see [LICENSE](LICENSE) for details.