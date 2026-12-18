"""In-memory lowering example. No transport or restart guarantees."""
from collections import Counter


def fulfilled(expected, observed):
    return Counter(expected) == Counter(observed)


def dispatch(waiters, revision, compute, resume):
    eligible = tuple(waiters)
    answer = compute()
    for parent, stage, occurrence in eligible:
        resume((parent, stage, occurrence, revision), answer)


def main():
    p = ("P", "A", 1, 7)
    q = ("Q", "F", 2, 7)
    expected = [p, q]
    calls, effects = [], []

    def compute():
        calls.append(1)
        return "shared answer"

    def resume(continuation, answer):
        assert answer == "shared answer"
        effects.append(continuation)

    dispatch([("P", "A", 1), ("Q", "F", 2)], 7, compute, resume)
    assert len(calls) == 1 and fulfilled(expected, effects)
    cases = [
        ("normal", effects, True),
        ("reversed", [q, p], True),
        ("duplicate", [p, p], False),
        ("swapped", [("P", "F", 1, 7), ("Q", "A", 2, 7)], False),
        ("extra", [p, q, q], False),
        ("stale", [p, ("Q", "F", 2, 6)], False),
    ]
    for name, observed, valid in cases:
        result = fulfilled(expected, observed)
        print(name, "count", len(observed) == 2, "join", result)
        assert result == valid


if __name__ == "__main__":
    main()
