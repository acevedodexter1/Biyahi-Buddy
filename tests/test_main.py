import csv
import os
import tempfile
import unittest
from unittest.mock import Mock, patch

import numpy as np

import main


class MainFeatureTests(unittest.TestCase):
    def test_startup_diagnostics_checks_model_sound_and_camera(self):
        camera = Mock()
        camera.isOpened.return_value = True
        with patch.object(main.cv2, "VideoCapture", return_value=camera), patch(
            "main.validate_alarm", return_value=True
        ):
            cap, audio_available = main._run_startup_diagnostics()

        self.assertIs(cap, camera)
        self.assertTrue(audio_available)

    def test_main_logs_warning_and_finishes_session_on_quit(self):
        with tempfile.TemporaryDirectory() as log_dir:
            frame = np.zeros((120, 320, 3), dtype=np.uint8)
            camera = Mock()
            camera.read.return_value = (True, frame)
            detector = Mock()
            detector.process.return_value = (frame, False, 0.3, [], [], True)

            with patch(
                "main._run_startup_diagnostics", return_value=(camera, True)
            ), patch("main.DrowsinessDetector", return_value=detector), patch(
                "main.config.LOG_DIR", log_dir
            ), patch("main.cv2.imshow"), patch(
                "main.cv2.waitKey", return_value=ord("q")
            ), patch("main.cv2.destroyAllWindows"), patch(
                "main.stop_alarm"
            ), patch("main.draw_ui") as draw_ui:
                main.main()

            camera.release.assert_called_once()
            detector.close.assert_called_once()
            self.assertEqual(draw_ui.call_args.args[-1], 1)

            log_path = os.path.join(log_dir, os.listdir(log_dir)[0])
            with open(log_path, newline="", encoding="utf-8") as log_file:
                rows = list(csv.DictReader(log_file))

            events = [row["event"] for row in rows]
            self.assertIn("LOW_LIGHT", events)
            self.assertEqual(events[-1], "SESSION_SUMMARY")
            self.assertEqual(rows[-1]["details"], "reason=user_quit")


if __name__ == "__main__":
    unittest.main()
