"""Report only provider tokens when measured. Missing billing data is not zero."""
import importlib.util
import unittest

from .support import ROOT

spec = importlib.util.spec_from_file_location("measures", ROOT / "benchmarks/v25/metrics.py")
metrics = importlib.util.module_from_spec(spec)
spec.loader.exec_module(metrics)


class MeasurementTest(unittest.TestCase):
    def test_calls_require_real_nonnegative_usage_and_distinct_ids(self):
        row = dict(role="BA", call_id="1", input_tokens=20, output_tokens=4)
        self.assertIsNone(metrics.usage_by_role(None))
        for bad in ([], [row, row], [dict(row, output_tokens=-1)], [dict(row, input_tokens=True)]):
            with self.assertRaises(ValueError):
                metrics.usage_by_role(bad)
        result = metrics.usage_by_role([row, dict(row, call_id="2")])
        self.assertEqual(result, {"BA": {"input_tokens": 40, "output_tokens": 8}})

    def test_reports_use_the_same_task_window(self):
        for folder in metrics.RUNS.values():
            entry = metrics.summarize(folder / "clock")
            self.assertEqual(entry["handoffs"], 0)
            self.assertEqual(entry["last_owner_to_prepare_s"], entry["seconds_since_start"]["prepare-close"][0])
            self.assertIsNone(entry["provider_usage"])
