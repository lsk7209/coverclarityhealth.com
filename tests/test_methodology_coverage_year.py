from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class MethodologyCoverageYear(unittest.TestCase):
    def test_archive_model_and_official_2027_checks_stay_distinct(self):
        page = (ROOT / "methodology.html").read_text(encoding="utf-8")
        self.assertIn('Shopping for 2027 Florida coverage?', page)
        self.assertIn('2026 planning model only', page)
        self.assertIn('residential ZIP code', page)
        self.assertIn('2027 quotes or eligibility decisions', page)
        self.assertIn('canonical" href="https://coverclarityhealth.com/methodology.html"', page)
        self.assertLess(page.index('id="verify-coverage-year"'), page.index('<h2>Inputs</h2>'))
        for path in ('marketplaces-map', 'health-insurance-plans-estimator-overview',
                     'marketplace-in-your-state', 'income-and-household-information',
                     'dates-and-deadlines', 'how-to-apply', 'find-assistance'):
            self.assertIn(path, page)
