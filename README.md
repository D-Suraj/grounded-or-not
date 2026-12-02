# Grounded or not

A small Python 3 checker for customer-support answers. Give it a reference policy and an answer. It returns an ordered JSON list of claims, verdicts and the policy sentence supporting each match. It runs offline with the Python standard library.

The candidate supplied the drill, goggles and fee-waiver answers. Codex combined the drill and waiver sentences for the mixed case, wrote the implementation, fictional policy and tests, and ran the checks.

## Run

From the project directory, run the three core cases and a nighttime goggles example with one command.

```sh
python checker.py
```

To check your own text, pass the reference and answer as two quoted arguments.

```sh
python checker.py "You can borrow a drill for three days." "You can borrow a drill for 3 days, but we charge a deposit."
```

The borrowing period matches the policy. The deposit gets an unsupported verdict and a null evidence field because the reference gives no deposit rule.

## Approach

1. Index complete policy sentences and keep their original text as evidence.
2. Split an answer at sentence boundaries, semicolons and simple conjunctions such as “but we”. Keep sentences with recognized qualifiers such as “only if” together.
3. Compare whole claims after folding case and whitespace, removing trailing periods, and converting “one” through “ten” to digits before day and hour units. This matches “three days” to “3 days” while preserving changes to durations, units and negation.
4. For a complete loan-duration rule, allow “a drill” to support “the drill” when the item and duration match. This assumes the customer is asking about a drill covered by the generic rule. A rule about one particular drill cannot establish a general policy.

## Check the results

```sh
python -m unittest -v
```

The tests check claim boundaries, verdicts, evidence quotes, and changes to the item, duration, unit, negation and fee-waiver condition. They also check the direction of the loan rule and that its conditions stay attached.

| Example | Expected result |
| --- | --- |
| Borrow a drill for 3 days | Supported by the three-day loan rule |
| Waive only once in 3 weeks | Unsupported because the policy gives no waiver frequency |
| Three-day drill loan plus the waiver frequency | Loan supported, frequency unsupported |
| Lend goggles if borrowing at night | The checker returns unsupported. Assuming a nighttime drill loan, the every-drill policy covers it. The checker misses that inference. |

## Limitations and next change

“Unsupported” means the checker found no matching policy sentence. A valid paraphrase such as “Drill loans last three days” will miss. An exception in a separate sentence can also cause a false positive. For example, given “We lend drills. This excludes cordless models.” the broad answer “We lend drills.” matches without surfacing the exception. Compound sentences outside the small splitting rules can receive one combined verdict.

The next change would be to test cross-sentence exceptions. Paired examples with and without a qualifying sentence would show whether including neighboring policy sentences prevents the overly broad verdict.
