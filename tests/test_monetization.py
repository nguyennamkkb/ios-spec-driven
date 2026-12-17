"""01-prd states how the product succeeds and, when it sells, how value turns into revenue."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_ios_spec_trace as base  # noqa: E402

PAID = (
    "\n## 10. Monetization\n\n| Plan | Price | Trial | Unlocks | Moment |\n|---|---|---|---|---|\n"
    "| Plus | Assumption: 4.99 per month | 7 days | F-01 | after the first logged week |\n"
    "\n| Stage | Metric | Target | Window | KPI |\n|---|---|---|---|---|\n"
    "| paywall-view | Activated users who see the offer | 60 % | first 14 days | — |\n"
    "| purchase | Offer viewers who buy | 4 % | first 14 days | — |\n"
    "| renewal | Subscribers who renew | 70 % | first renewal | — |\n")


def paid_spec(monetization="subscription", section=PAID):
    files = dict(base.build())
    prd = files["01-prd.md"].replace("market: researched", f"market: researched\nmonetization: {monetization}", 1)
    files["01-prd.md"] = prd.replace("\n## Open questions", section + "\n## Open questions", 1)
    key = next(k for k in files if k.startswith("03-wireframes/WF-SCR-08"))
    files[key] = files[key].replace("· Block\n", "· Block\nAccess: plus\n", 1)
    return files


class Monetization(unittest.TestCase):
    scan = base.TraceScan.scan
    assert_error = base.TraceScan.assert_error

    def test_paid_spec_with_a_complete_flow_is_clean(self):
        res = self.scan(paid_spec())
        self.assertEqual(0, res.returncode, res.stdout)

    def test_success_criteria_heading_is_required(self):
        files = dict(base.build())
        files["01-prd.md"] = files["01-prd.md"].replace("## 9. Success criteria", "## 9. Goals", 1)
        self.assert_error(files, "9. Success criteria")

    def test_every_release_needs_a_success_row(self):
        files = dict(base.build())
        files["01-prd.md"] = files["01-prd.md"].replace("| v1.1 | Widget users among actives", "| v9 | Widget users among actives", 1)
        self.assert_error(files, "has no row for release v1.1")

    def test_success_row_needs_a_numeric_target(self):
        files = dict(base.build())
        files["01-prd.md"] = files["01-prd.md"].replace("≥ 4", "more", 1)
        self.assert_error(files, "needs a metric, a numeric target and a measurement window")

    def test_unknown_monetization_is_an_error(self):
        self.assert_error(paid_spec("barter"), "monetization must be")

    def test_paid_plan_needs_the_monetization_section(self):
        self.assert_error(paid_spec(section=""), "10. Monetization")

    def test_subscription_funnel_needs_renewal(self):
        self.assert_error(paid_spec(section=PAID.replace("| renewal |", "| trial |")), "'renewal' row")

    def test_funnel_target_must_be_numeric(self):
        self.assert_error(paid_spec(section=PAID.replace("60 %", "high")), "'paywall-view' row")

    def test_plan_must_unlock_a_feature(self):
        self.assert_error(paid_spec(section=PAID.replace("| F-01 |", "| nothing |")), "needs a price, the F it unlocks")

    def test_paid_block_needs_a_paid_product(self):
        files = paid_spec()
        files["01-prd.md"] = files["01-prd.md"].replace("monetization: subscription", "monetization: free", 1)
        self.assert_error(files, "monetization is 'free'")

    def test_paid_block_whose_feature_is_in_no_plan_warns(self):
        res = self.scan(paid_spec(section=PAID.replace("| F-01 |", "| F-02 |")))
        self.assertEqual(0, res.returncode, res.stdout)
        self.assertIn("is in no plan's Unlocks", res.stdout)


if __name__ == "__main__":
    unittest.main()
