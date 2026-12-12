# Created and owned by Shoukhin.
import unittest,json
from pathlib import Path
from core import run,workload
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_runs(self):self.assertEqual(len(run(E)["elapsed_ns"]),3)
    def test_digest(self):self.assertEqual(run(E)["digest"],workload("text-index",100))
    def test_deterministic(self):self.assertEqual(workload("hash-chain",10),workload("hash-chain",10))
    def test_distinct(self):self.assertNotEqual(workload("hash-chain",10),workload("hash-chain",11))
    def test_median(self):
        r=run(E);self.assertGreaterEqual(r["median_ns"],r["minimum_ns"])
    def test_invalid(self):
        with self.assertRaises(ValueError):run(dict(E,workload="unknown"))
    def test_budget(self):
        with self.assertRaises(ValueError):run(dict(E,iterations=100000,repeats=20))
    def test_hash_workload(self):self.assertEqual(len(run(dict(E,workload="hash-chain"))["digest"]),64)
