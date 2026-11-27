import cv2
import config

def draw_eye_dots(frame, pts, color=(0,255,0)):
    for pt in pts:
        cv2.circle(frame,pt,2,color,-1)
    
def draw_ui(
    frame,
    ear,
    is_drowsy,
    face_detected,
    brightness,
    audio_available,
    fps,
    elapsed,
    frame_count,
    drowsy_events,
    warning_events,
):
    low_light = brightness < config.LOW_LIGHT_THRESHOLD
    if is_drowsy:
        state = "DROWSINESS DETECTED"
        state_color = (0, 0, 255)
    elif not face_detected:
        state = "NO FACE DETECTED"
        state_color = (0, 165, 255)
    else:
        state = "MONITORING"
        state_color = (0, 220, 0)

    cv2.rectangle(frame, (0, 0), (frame.shape[1], 154), (24, 24, 24), -1)
    cv2.putText(frame, f"Biyahe Buddy | {state}", (12, 27),
                cv2.FONT_HERSHEY_SIMPLEX, 0.62, state_color, 2)
    cv2.putText(frame, f"EAR: {ear:.2f} / {config.EAR_THRESHOLD:.2f}", (12, 55),
                cv2.FONT_HERSHEY_SIMPLEX, 0.52, (235, 235, 235), 1)

    face_status = "DETECTED" if face_detected else "MISSING - check camera position"
    face_color = (200, 200, 200) if face_detected else (0, 165, 255)
    cv2.putText(frame, f"Face: {face_status}", (12, 82),
                cv2.FONT_HERSHEY_SIMPLEX, 0.48, face_color, 1)

    light_status = "LOW - improve lighting" if low_light else "OK"
    light_color = (0, 165, 255) if low_light else (200, 200, 200)
    cv2.putText(frame, f"Lighting: {light_status} ({brightness:.0f}/255)", (12, 107),
                cv2.FONT_HERSHEY_SIMPLEX, 0.48, light_color, 1)

    sound_status = "READY" if audio_available else "UNAVAILABLE"
    elapsed_minutes, elapsed_seconds = divmod(int(elapsed), 60)
    dashboard = (
        f"Sound: {sound_status} | FPS: {fps:.1f} | "
        f"Time: {elapsed_minutes:02d}:{elapsed_seconds:02d} | "
        f"Frames: {frame_count} | Drowsy: {drowsy_events} | "
        f"Warnings: {warning_events}"
    )
    cv2.putText(frame, dashboard, (12, 136),
                cv2.FONT_HERSHEY_SIMPLEX, 0.43, (210, 210, 210), 1)