import unittest
from countdown import display


class StopwatchTest(unittest.TestCase):
    def test_start(self):
        self.assertEqual(display(0), "00:00")

    def test_duration(self):
        self.assertEqual(display(75), "01:15")

    def test_first_minute_boundary(self):
        for seconds, expected in ((59, "00:59"), (60, "01:00"), (61, "01:01")):
            with self.subTest(seconds=seconds):
                self.assertEqual(display(seconds), expected)
