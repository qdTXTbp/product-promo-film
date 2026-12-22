import copy
import json
import pathlib
import unittest
from check_promo import check_manifest

BASE = json.loads((pathlib.Path(__file__).resolve().parents[1]/"assets"/"sample-manifest.json").read_text(encoding="utf-8"))
class TestPromo(unittest.TestCase):
    def test_good(self):
        self.assertEqual(check_manifest(BASE), [])
    def test_gap(self):
        m=copy.deepcopy(BASE); m["shots"][1]["start"]+=1
        self.assertTrue(any("gap or overlap" in e for e in check_manifest(m)))
    def test_overlap(self):
        m=copy.deepcopy(BASE); m["shots"][1]["start"]-=1
        self.assertTrue(any("gap or overlap" in e for e in check_manifest(m)))
    def test_claim(self):
        m=copy.deepcopy(BASE); m["claims"][0]["status"]="unverified"
        self.assertTrue(any("unverified claim" in e for e in check_manifest(m)))
    def test_prototype_label(self):
        m=copy.deepcopy(BASE); m["claims"][0].pop("label")
        self.assertTrue(any("prototype" in e for e in check_manifest(m)))
    def test_bad_ref(self):
        m=copy.deepcopy(BASE); m["shots"][1]["claims"]=["missing"]
        self.assertTrue(any("unknown claim" in e for e in check_manifest(m)))
    def test_odd_dimensions(self):
        m=copy.deepcopy(BASE); m["width"]=1921
        self.assertTrue(any("even" in e for e in check_manifest(m)))
    def test_tail(self):
        m=copy.deepcopy(BASE); m["shots"][-1]["end"]-=1
        self.assertTrue(any("last shot end" in e for e in check_manifest(m)))
    def test_bad_type(self):
        m=copy.deepcopy(BASE); m["shots"][0]["start"]="0"
        self.assertTrue(any("invalid" in e for e in check_manifest(m)))
if __name__=="__main__": unittest.main()

