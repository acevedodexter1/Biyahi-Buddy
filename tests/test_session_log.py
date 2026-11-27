import csv
import os
import tempfile
import unittest

from session_log import SessionLogger


class SessionLoggerTests(unittest.TestCase):
    def test_records_events_and_session_summary(self):
        with tempfile.TemporaryDirectory() as log_dir:
            logger = SessionLogger(log_dir)
            logger.record_frame()
            logger.record_event("FACE_LOST", brightness=30)
            logger.record_event("DROWSINESS_STARTED", ear=0.18)
            logger.finish("user_quit")

            with open(logger.path, newline="", encoding="utf-8") as log_file:
                rows = list(csv.DictReader(log_file))

            self.assertEqual(
                [row["event"] for row in rows],
                [
                    "SESSION_STARTED",
                    "FACE_LOST",
                    "DROWSINESS_STARTED",
                    "SESSION_SUMMARY",
                ],
            )
            summary = rows[-1]
            self.assertEqual(summary["frames"], "1")
            self.assertEqual(summary["drowsy_events"], "1")
            self.assertEqual(summary["warning_events"], "1")
            self.assertEqual(summary["details"], "reason=user_quit")

    def test_creates_log_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            log_dir = os.path.join(temp_dir, "logs")
            logger = SessionLogger(log_dir)
            logger.finish("test")

            self.assertTrue(os.path.isfile(logger.path))


if __name__ == "__main__":
    unittest.main()
