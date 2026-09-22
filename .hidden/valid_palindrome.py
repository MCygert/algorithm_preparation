"""
LC 125 — Valid Palindrome  [Easy]
HIDDEN tests — nie pokazywać, dopoki uzytkownik nie napisze "skonczone".

Import rozwiazania z code/valid_palindrome.py i odpalenie tych przypadkow.
"""
import random
import string
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
from valid_palindrome import Solution  # noqa: E402


CASES = [
    # (args, expected)
    ((".,",), True),                     # same znaki niealfanumeryczne -> pusty string po filtrze
    (("0P",), False),                    # isalnum True po obu stronach, ale rozne znaki (cyfra vs litera)
    (("A1B2b1a",), True),                # mieszanie liter/cyfr i wielkosci liter
    ((".,A..A,.",), True),               # niealfanumeryczne na obu koncach i w srodku
    (("ab_a",), True),                   # podkreslnik nie jest alnum -> filtrowany, "aba" to palindrom
    (("Was it a car or a cat I saw?",), True),
]


def perf_case():
    random.seed(42)
    core = "".join(random.choice(string.ascii_letters) for _ in range(500_000))
    big_palindrome = core + core[::-1]
    big_non_palindrome = big_palindrome[:-1] + "!"
    return [
        ((big_palindrome,), True),
        ((big_non_palindrome,), False),
    ]


def run():
    s = Solution()
    failed = 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.isPalindrome(*args)
        except Exception as e:
            print(f"hidden_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"hidden_{i}: OK")
        else:
            print(f"hidden_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    perf_cases = perf_case()
    for j, (args, expected) in enumerate(perf_cases, 1):
        start = time.perf_counter()
        try:
            got = s.isPalindrome(*args)
        except Exception as e:
            print(f"hidden_perf_{j}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        elapsed = time.perf_counter() - start
        status = "OK" if got == expected else "FAIL"
        if status == "FAIL":
            failed += 1
        print(f"hidden_perf_{j}: {status}  ({elapsed:.3f}s, len={len(args[0])})")

    total = len(CASES) + len(perf_cases)
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
