from pathlib import Path
import math
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"skills"/"engineerr"/"scripts"))
from sketch import profile_part
from engineerr import export


class SketchTest(unittest.TestCase):
    def setUp(self):
        self.spec = dict(unit="mm", name="Plate", outline=[[0,0],[60,0],[60,30],[0,30]],
                         thickness=5, holes=[dict(center=[10,15],diameter=5),
                                             dict(center=[50,15],diameter=5)])

    def test_plate_and_roundtrip(self):
        p = profile_part(self.spec)
        self.assertAlmostEqual(p.solid.Volume(), (60*30-2*math.pi*2.5**2)*5, places=4)
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)/"plate"
            export([p], dest, "Plate", ["step","stl","3mf"])
            for name in ("Plate.step","Plate.stl","Plate.3mf","report.json"):
                self.assertTrue((dest/name).is_file())

    def test_overlapping_and_external_holes(self):
        for center in ([11,15], [61,15], [0,15], [2.5,15]):
            self.spec["holes"][1]["center"] = center
            with self.assertRaises(ValueError):
                profile_part(self.spec)

    def test_units(self):
        self.spec["unit"] = "inch"
        with self.assertRaises(ValueError):
            profile_part(self.spec)
