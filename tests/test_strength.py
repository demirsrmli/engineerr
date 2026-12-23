from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"skills"/"engineerr"/"scripts"))
from strength import beam


class StrengthTest(unittest.TestCase):
    def test_cantilever(self):
        r = beam("cantilever", 100, 20, 10, 10, 2000)
        self.assertAlmostEqual(r["inertia_mm4"], 20 * 1000 / 12)
        self.assertAlmostEqual(r["nominal_bending_stress_mpa"], 3)
        self.assertAlmostEqual(r["max_deflection_mm"], 1)
        self.assertFalse(r["safety_certification"])
        self.assertEqual(r["warnings"], [])

    def test_simply_supported(self):
        r = beam("simply-supported", 100, 20, 10, 10, 2000)
        self.assertAlmostEqual(r["nominal_bending_stress_mpa"], 0.75)
        self.assertAlmostEqual(r["max_deflection_mm"], 0.0625)

    def test_invalid_and_warning(self):
        for bad in (0, -1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                beam("cantilever", 100, 20, 10, bad, 2000)
        self.assertTrue(beam("cantilever", 50, 20, 10, 10, 2000)["warnings"])
        self.assertTrue(beam("cantilever", 100, 20, 10, 100, 2000)["warnings"])
