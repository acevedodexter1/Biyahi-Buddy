import csv
import os
import time
from datetime import datetime


class SessionLogger:
    def __init__(self, log_dir):
        self.started_at = time.monotonic()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        os.makedirs(log_dir, exist_ok=True)
        self.path = os.path.join(log_dir, f"session_{timestamp}.csv")
        self._file = open(self.path, "w", newline="", encoding="utf-8")
        self._writer = csv.writer(self._file)
        self._writer.writerow(
            [
                "timestamp",
                "elapsed_seconds",
                "event",
                "ear",
                "brightness",
                "frames",
                "drowsy_events",
                "warning_events",
                "details",
            ]
        )
        self.frame_count = 0
        self.drowsy_events = 0
        self.warning_events = 0
        self._closed = False
        self.record_event("SESSION_STARTED")

    def record_frame(self):
        self.frame_count += 1

    def record_event(self, event, ear=None, brightness=None, details=""):
        if self._closed:
            raise RuntimeError("Cannot write to a closed session log.")

        if event == "DROWSINESS_STARTED":
            self.drowsy_events += 1
        warning_events = {
            "FACE_LOST",
            "LOW_LIGHT",
            "AUDIO_UNAVAILABLE",
            "CAMERA_READ_FAILED",
        }
        if event in warning_events:
            self.warning_events += 1

        elapsed = time.monotonic() - self.started_at
        self._writer.writerow(
            [
                datetime.now().astimezone().isoformat(timespec="seconds"),
                f"{elapsed:.2f}",
                event,
                "" if ear is None else f"{ear:.3f}",
                "" if brightness is None else f"{brightness:.1f}",
                self.frame_count,
                self.drowsy_events,
                self.warning_events,
                details,
            ]
        )
        self._file.flush()

    def finish(self, reason):
        if self._closed:
            return

        self.record_event("SESSION_SUMMARY", details=f"reason={reason}")
        self._file.close()
        self._closed = True
