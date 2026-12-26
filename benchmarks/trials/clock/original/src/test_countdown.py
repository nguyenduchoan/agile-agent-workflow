import unittest
from countdown import display


class StopwatchTest(unittest.TestCase):
    def test_start(self):
        self.assertEqual(display(0), "00:00")

    def test_duration(self):
        self.assertEqual(display(75), "01:15")
