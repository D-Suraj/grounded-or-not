"""A fictional tool library's policy and answers supplied by the candidate."""

POLICY = (
    "You can borrow a drill for three days. "
    "We lend safety goggles with every drill. "
    "We waive late fees only if the library closes unexpectedly."
)

LOAN = "you can borrow the drill for 3 days"
WAIVER = "we waive only once in 3 weeks"
CASES = {
    "supported": LOAN,
    "unsupported": WAIVER,
    "mixed": LOAN + "\n" + WAIVER,
    "nighttime goggles": "we lend safety goggles if you borrow night time",
}
