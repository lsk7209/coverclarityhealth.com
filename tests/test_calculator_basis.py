from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CalculatorBasis(unittest.TestCase):
    def setUp(self):
        self.page = (ROOT / "index.html").read_text(encoding="utf-8")

    def test_2026_coverage_uses_2025_poverty_guidelines(self):
        self.assertIn("const FPL_BASE = 15650;", self.page)
        self.assertIn("const FPL_ADD = 5500;", self.page)

    def test_current_law_uses_2026_applicable_percentages(self):
        for band in ("3.14, 4.19", "4.19, 6.60", "6.60, 8.44", "8.44, 9.96", "return .0996;"):
            self.assertIn(band, self.page)

    def test_inputs_stay_out_of_the_address_bar(self):
        self.assertNotIn("history.replaceState", self.page)


if __name__ == "__main__":
    unittest.main()
