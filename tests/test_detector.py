import unittest
from types import SimpleNamespace
from unittest.mock import Mock

import numpy as np

from detector import DrowsinessDetector


class DrowsinessDetectorTests(unittest.TestCase):
    def test_lost_face_resets_closed_eye_counter(self):
        detector = DrowsinessDetector.__new__(DrowsinessDetector)
        detector.frame_counter = 12
        detector.alarm_on = True
        detector.detector = Mock()
        detector.detector.detect.return_value = SimpleNamespace(face_landmarks=[])

        result = detector.process(np.zeros((32, 32, 3), dtype=np.uint8))

        self.assertFalse(result[1])
        self.assertFalse(result[5])
        self.assertEqual(detector.frame_counter, 0)
        self.assertFalse(detector.alarm_on)


if __name__ == "__main__":
    unittest.main()
