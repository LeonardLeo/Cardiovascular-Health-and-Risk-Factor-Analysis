import unittest
import tempfile
from pathlib import Path
from Analysis import analyse, ROOT
class AnalysisTests(unittest.TestCase):
    def test_actual_records(self):
        r=analyse(ROOT/"Data/cardio_base.csv",ROOT/"Data/cardio_alco.csv")
        a=r["audit"]
        self.assertEqual(a["base_rows"],70000)
        self.assertEqual(a["matched_ids"],56903)
        self.assertEqual(a["base_only_ids"],13097)
        self.assertEqual(a["invalid_bp"],1334)
        self.assertEqual(a["invalid_bmi"],44)
        self.assertEqual(a["matched_ids"]+a["base_only_ids"],a["base_rows"])
        self.assertEqual(a["matched_ids"]+a["alcohol_only_ids"],a["alcohol_rows"])
        self.assertEqual(sum(v[0] for _,v in r["cells"]),a["base_rows"])
        self.assertEqual(sum(v[1] for _,v in r["cells"])+a["invalid_bp"],a["base_rows"])
        self.assertEqual(sum(v[5] for _,v in r["cells"])+a["invalid_bmi"],a["base_rows"])
        for _,v in r["cells"]:
            self.assertLessEqual(v[2],v[1])
            self.assertEqual(sum(v[7]),v[1])
            self.assertEqual(sum(v[8]),v[1])
            self.assertEqual(sum(v[9]),v[5])
    def test_invalid_and_unmatched(self):
        with tempfile.TemporaryDirectory() as tmp:
            b=Path(tmp)/"b.csv"; a=Path(tmp)/"a.csv"
            b.write_text("id,age,gender,height,weight,ap_hi,ap_lo,cholesterol,smoke\n1,18262,1,170,70,150,85,1,0\n2,18262,2,170,70,80,100,3,1\n")
            a.write_text("id;alco\n1;0\n3;1\n")
            r=analyse(b,a)
            self.assertEqual(r["audit"]["matched_ids"],1)
            self.assertEqual(r["audit"]["unknown_alcohol"],1)
            self.assertEqual(r["audit"]["invalid_bp"],1)
            self.assertEqual(sum(v[2] for _,v in r["cells"]),1)
            self.assertEqual(sum(v[5] for _,v in r["cells"]),2)
            a.write_text("id;alco\n1;0\n1;1\n")
            with self.assertRaises(ValueError): analyse(b,a)
if __name__=="__main__": unittest.main()
