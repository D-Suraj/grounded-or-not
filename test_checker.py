import unittest

from checker import check
from examples import CASES, POLICY


class GroundingTests(unittest.TestCase):
    def test_three_examples_with_exact_evidence(self):
        expected = {
            "supported": [("You can borrow a drill for 3 days.", "supported",
                           "You can borrow a drill for three days.")],
            "unsupported": [("We waive late fees.", "unsupported", None)],
            "mixed": [("We lend safety goggles with every drill", "supported",
                       "We lend safety goggles with every drill."),
                      ("you can keep the drill for a week.", "unsupported", None)],
        }
        for name, answer in CASES.items():
            with self.subTest(case=name):
                rows = check(POLICY, answer)
                self.assertEqual([(r["claim"], r["verdict"], r["evidence"]) for r in rows],
                                 expected[name])

    def test_near_matches_preserve_meaning_changing_details(self):
        for claim in [
            "You can borrow a drill for four days.",
            "You can borrow a drill for three hours.",
            "We do not lend safety goggles with every drill.",
            "We waive late fees only if the borrower asks.",
        ]:
            with self.subTest(claim=claim):
                self.assertEqual(check(POLICY, claim), [
                    {"claim": claim, "verdict": "unsupported", "evidence": None}
                ])


if __name__ == "__main__":
    unittest.main()
