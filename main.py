import os
import time

import cv2
from detector import DrowsinessDetector
from alert import play_alarm, stop_alarm, validate_alarm
from utils import draw_ui, draw_eye_dots
from session_log import SessionLogger
import config


def _run_startup_diagnostics():
    print("Startup diagnostics:")
    if not os.path.isfile(config.MODEL_PATH):
        raise FileNotFoundError(f"Face landmark model not found: {config.MODEL_PATH}")
    print("  Face model file: OK")

    audio_available = validate_alarm(config.ALARM_PATH)
    if audio_available:
        print("  Alert sound: OK")
    else:
        print(f"  Warning: Alert sound unavailable: {config.ALARM_PATH}")

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        cap.release()
        raise RuntimeError("Unable to open webcam at camera index 0.")
    print("  Webcam: OK")
    return cap, audio_available


def main():
    cap = None
    detector = None
    session = None
    end_reason = "error"

    try:
        cap, audio_available = _run_startup_diagnostics()
        detector = DrowsinessDetector()
        print("  Face landmark model: loaded")

        session = SessionLogger(config.LOG_DIR)
        if not audio_available:
            session.record_event("AUDIO_UNAVAILABLE")

        started_at = time.monotonic()
        frame_count = 0
        previous_drowsy = False
        previous_face_detected = None
        previous_low_light = None
        end_reason = "user_quit"

        while True:
            ret, frame = cap.read()
            if not ret:
                end_reason = "camera_read_failed"
                session.record_event("CAMERA_READ_FAILED")
                print("Webcam stopped returning frames.")
                break

            frame, is_drowsy, avg_ear, left_pts, right_pts, face_detected = (
                detector.process(frame)
            )
            brightness = cv2.mean(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))[0]
            low_light = brightness < config.LOW_LIGHT_THRESHOLD

            if face_detected != previous_face_detected:
                event = "FACE_FOUND" if face_detected else "FACE_LOST"
                session.record_event(event, avg_ear, brightness)
                previous_face_detected = face_detected

            if low_light != previous_low_light:
                event = "LOW_LIGHT" if low_light else "LIGHTING_NORMAL"
                session.record_event(event, avg_ear, brightness)
                previous_low_light = low_light

            if is_drowsy and not previous_drowsy:
                session.record_event("DROWSINESS_STARTED", avg_ear, brightness)
            elif previous_drowsy and not is_drowsy:
                session.record_event("DROWSINESS_ENDED", avg_ear, brightness)
            previous_drowsy = is_drowsy

            if is_drowsy and audio_available:
                play_alarm(config.ALARM_PATH)
            else:
                stop_alarm()

            frame_count += 1
            session.record_frame()
            elapsed = time.monotonic() - started_at
            fps = frame_count / elapsed if elapsed > 0 else 0.0

            draw_ui(
                frame,
                avg_ear,
                is_drowsy,
                face_detected,
                brightness,
                audio_available,
                fps,
                elapsed,
                frame_count,
                session.drowsy_events,
                session.warning_events,
            )
            draw_eye_dots(frame, left_pts)
            draw_eye_dots(frame, right_pts)

            cv2.imshow("Biyahe Buddy", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        try:
            stop_alarm()
        finally:
            try:
                if detector is not None:
                    detector.close()
            finally:
                if cap is not None:
                    cap.release()
                cv2.destroyAllWindows()
                if session is not None:
                    session.finish(end_reason)


if __name__ == "__main__":
    main()