import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

EAR_THRESHOLD = 0.25
CONSEC_FRAMES = 20
MIN_FACE_DETECTION_CONFIDENCE = 0.7
MIN_TRACKING_CONFIDENCE = 0.7
LOW_LIGHT_THRESHOLD = 45

MODEL_PATH = os.path.join(BASE_DIR, "models", "face_landmarker.task")

ALARM_PATH = os.path.join(BASE_DIR, "assets", "sound.wav")
LOG_DIR = os.path.join(BASE_DIR, "logs")