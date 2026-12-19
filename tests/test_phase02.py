"""Run with TAXI_CSV=data/2017_Yellow_Taxi_Trip_Data.csv python -m unittest discover -s tests."""
import os
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from eda import analyze

class TestPhase02(unittest.TestCase):
    @unittest.skipUnless(os.getenv("TAXI_CSV"), "Provide the authorized source CSV via TAXI_CSV")
    def test_verified_sample(self):
        with tempfile.TemporaryDirectory() as tmp:
            d,eligible,tables,s=analyze(os.environ["TAXI_CSV"],tmp)
            self.assertEqual(s["source_sha256"],"252200044ec1677a763eb3386333a3a1737daa608110639cb13b197fa1324b6d")
            self.assertEqual(len(d),22699)
            self.assertEqual(len(eligible),22475)
            self.assertEqual(s["screened_out"],224)
            self.assertEqual(s["scopes"]["screened_duration_le_120"]["trips"],22428)
            self.assertEqual(s["scopes"]["screened_duration_iqr"]["trips"],21262)
            self.assertEqual(int(tables["iqr_raw"].loc["duration_minutes","flagged"]),1228)
            self.assertAlmostEqual(s["scopes"]["raw"]["recorded_total_usd"],370232.09,places=2)
            self.assertEqual(s["scatter_public_trips"]+s["scatter_suppressed_trips"],len(eligible))
            self.assertTrue(tables["scatter_bins"].trips.ge(5).all())
            self.assertEqual(len(list(Path(tmp).glob("*.svg"))),6)

if __name__=="__main__":unittest.main()
