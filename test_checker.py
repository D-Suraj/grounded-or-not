import unittest

from checker import check
from examples import CASES, POLICY


class GroundingTests(unittest.TestCase):
    def test_examples_with_exact_evidence(self):
        loan = ("you can borrow the drill for 3 days", "supported",
                "You can borrow a drill for three days.")
        waiver = ("we waive only once in 3 weeks", "unsupported", None)
        expected = {
            "supported": [loan],
            "unsupported": [waiver],
            "mixed": [loan, waiver],
            "nighttime goggles": [
                ("we lend safety goggles if you borrow night time", "unsupported", None)
            ],
        }
        self.assertEqual(CASES.keys(), expected.keys())
        for name, answer in CASES.items():
            with self.subTest(case=name):
                rows = check(POLICY, answer)
                self.assertEqual([(r["claim"], r["verdict"], r["evidence"]) for r in rows],
                                 expected[name])

    def test_near_matches_preserve_meaning_changing_details(self):
        for claim in [
            "You can borrow a drill for four days.",
            "You can borrow a drill for three hours.",
            "You can borrow the drill for four days.",
            "You can borrow the saw for three days.",
            "We do not lend safety goggles with every drill.",
            "We waive late fees only if the borrower asks.",
        ]:
            with self.subTest(claim=claim):
                self.assertEqual(check(POLICY, claim), [
                    {"claim": claim, "verdict": "unsupported", "evidence": None}
                ])

    def test_specific_or_conditional_loan_cannot_establish_a_broader_rule(self):
        for policy, answer in [
            ("You can borrow the drill for three days.", "You can borrow a drill for 3 days."),
            ("You can borrow a drill for three days if available.", "You can borrow the drill for 3 days."),
        ]:
            with self.subTest(policy=policy):
                self.assertEqual(check(policy, answer)[0]["verdict"], "unsupported")


if __name__ == "__main__":
    unittest.main()
