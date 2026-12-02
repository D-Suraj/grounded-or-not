"""Find evidence for individual claims in a short, plain-text policy."""

import argparse
import json
import re

from examples import CASES, POLICY


SENTENCE_BREAK = re.compile(r"(?<=[.!?])\s+|\n+")
CLAUSE_JOIN = re.compile(r",?\s+(?:and|but)\s+(?=(?:we|you|they|it)\b)", re.I)
QUALIFIER = re.compile(r"\b(if|when|unless|except|only|either|neither|provided)\b", re.I)
DIGITS = dict(zip("one two three four five six seven eight nine ten".split(), range(1, 11)))
NUMBER_WITH_UNIT = re.compile(r"\b(" + "|".join(DIGITS) + r")(?=\s+(?:days?|hours?)\b)")
LOAN_RULE = re.compile(r"you can borrow an? ([a-z]+) for (\d+ (?:days?|hours?))")


def sentences(text):
    return [part.strip() for part in SENTENCE_BREAK.split(text) if part.strip()]


def claims(answer):
    for sentence in sentences(answer):
        # Keep a condition attached even when its sentence contains a conjunction.
        if QUALIFIER.search(sentence):
            yield sentence
            continue
        for fragment in re.split(r";\s*", sentence):
            yield from (part for part in CLAUSE_JOIN.split(fragment) if part.strip())


def comparison_key(text):
    text = " ".join(text.casefold().split()).rstrip(".")
    return NUMBER_WITH_UNIT.sub(lambda match: str(DIGITS[match[1]]), text)


def check(reference, answer):
    """Return each claim in answer order, with its matching policy sentence."""
    # Index complete policy sentences. Extracting fragments from a rule could
    # accidentally strip a qualification from the evidence.
    evidence = {comparison_key(sentence): sentence for sentence in sentences(reference)}
    # Apply a generic loan period to the item under discussion. Never infer a
    # generic rule from a policy that mentions only a particular item.
    for key, sentence in list(evidence.items()):
        rule = LOAN_RULE.fullmatch(key)
        if rule:
            evidence.setdefault(f"you can borrow the {rule[1]} for {rule[2]}", sentence)
    results = []
    for claim in claims(answer):
        source = evidence.get(comparison_key(claim))
        results.append({
            "claim": claim,
            "verdict": "supported" if source is not None else "unsupported",
            "evidence": source,
        })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", nargs="?", help="reference policy in quotes")
    parser.add_argument("answer", nargs="?", help="answer to check in quotes")
    args = parser.parse_args()
    if args.reference is None:
        output = [{"case": case, "results": check(POLICY, answer)}
                  for case, answer in CASES.items()]
    elif args.answer is None:
        parser.error("supply both the reference and the answer, or neither to run the examples")
    else:
        output = check(args.reference, args.answer)
    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
