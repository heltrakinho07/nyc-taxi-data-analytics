import unittest
import json
import sys
from pathlib import Path
import pandas as pd
from scipy.stats import ttest_ind
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from inference import comparison

class TestInference(unittest.TestCase):
    def test_against_scipy(self):
        d=pd.DataFrame({"payment_type":[1,1,1,2,2,2],"fare_amount":[5,7,9,1,2,4]})
        result=comparison(d)
        ref=ttest_ind([5,7,9],[1,2,4],equal_var=False)
        self.assertAlmostEqual(result["p_value_two_sided"],ref.pvalue)
        self.assertAlmostEqual(result["ci95_low"],ref.confidence_interval().low)
        self.assertAlmostEqual(result["ci95_high"],ref.confidence_interval().high)
    def test_bad_group(self):
        with self.assertRaises(ValueError):comparison(pd.DataFrame({"payment_type":[1,1,2],"fare_amount":[1,2,3]}))
    def test_published(self):
        s=json.loads((ROOT/"results/phase_03/summary.json").read_text())
        v=s["scenarios"]["raw"]
        self.assertEqual(v["card"]["n"]+v["cash"]["n"]+s["excluded_other_payment_raw"],s["raw_rows"])
        self.assertAlmostEqual(v["card"]["mean"]-v["cash"]["mean"],v["difference_usd"])
        for g in s["scenarios"].values():
            self.assertLess(g["ci95_low"],g["difference_usd"])
            self.assertGreater(g["ci95_high"],g["difference_usd"])
if __name__=="__main__":unittest.main()
