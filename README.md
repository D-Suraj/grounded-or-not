# Grounded or not

A small Python 3 checker for customer-support answers. Give it a reference policy and an answer. It returns an ordered JSON list of claims, verdicts and the policy sentence supporting each match. It runs offline with the Python standard library.

Codex wrote the implementation, fictional policy, example answers and tests. It ran the examples and tests and reproduced the cross-sentence exception issue described below.

## Run

From the project directory, run the three tool-library examples with one command.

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

## Check the results

```sh
python -m unittest -v
```

The first test checks every claim, verdict and evidence quote in the three examples. The second changes a number, a unit, a negation and a fee-waiver condition. Each change should lose the evidence match.

| Example | Expected result |
| --- | --- |
| Borrow a drill for 3 days | Supported by the three-day loan rule |
| Waive late fees unconditionally | Unsupported because the waiver requires an unexpected closure |
| Include goggles and allow a week-long loan | Goggles supported, loan duration unsupported |

## Limitations and next change

“Unsupported” means the checker found no matching policy sentence. A valid paraphrase such as “Drill loans last three days” will miss. An exception in a separate sentence can also cause a false positive. For example, given “We lend drills. This excludes cordless models.” the broad answer “We lend drills.” matches without surfacing the exception. Compound sentences outside the small splitting rules can receive one combined verdict.

The next change would be to test cross-sentence exceptions. Paired examples with and without a qualifying sentence would show whether including neighboring policy sentences prevents the overly broad verdict.
