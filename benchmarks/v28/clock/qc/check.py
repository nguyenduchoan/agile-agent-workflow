"""Independent checks for the stopwatch display."""
import importlib.util
from pathlib import Path
import sys
import unittest


CASES = (
    (59, "00:59"),
    (60, "01:00"),
    (61, "01:01"),
    (0, "00:00"),
    (75, "01:15"),
    (9, "00:09"),
    (120, "02:00"),
    (5999, "99:59"),
    (6000, "100:00"),
)


class DisplayCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = Path(sys.argv[1]).resolve() / "countdown.py"
        sys.path.insert(0, str(source.parent))
        spec = importlib.util.spec_from_file_location("countdown", source)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        cls.display = staticmethod(module.display)

    def test_display(self):
        for seconds, expected in CASES:
            with self.subTest(seconds=seconds, expected=expected):
                self.assertEqual(self.display(seconds), expected)

    def test_negative(self):
        with self.assertRaises(ValueError):
            self.display(-1)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(DisplayCheck)
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
