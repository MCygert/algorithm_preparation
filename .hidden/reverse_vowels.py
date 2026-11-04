"""
LC 345 — Reverse Vowels of a String — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: "bcd" — brak samogłosek; szukanie samogłoski bez sprawdzania granic
  kończy się `IndexError` albo pętlą nieskończoną.
- test_2: "ab" — samogłoska tylko na początku; prawy wskaźnik musi się zatrzymać,
  zanim minie lewy, inaczej zamiana przestawia złe znaki.
- test_3: "ba" — lustrzane do test_2; łapie ujemny indeks przy schodzeniu w lewo.
- test_4: "aA" — wielkie i małe litery to różne znaki, ale obie są samogłoskami.
- test_5: "aeiou" — nieparzysta liczba samogłosek; środkowa zostaje na miejscu,
  a wskaźniki muszą się zatrzymać po spotkaniu (podwójna zamiana cofa wynik).
- test_6: "a.b,e 1U" — znaki inne niż litery zostają na swoich pozycjach.
- test_7 (perf): 3·10^5 znaków — sklejanie napisu przy każdej zamianie
  to O(n²).
"""
import random
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "reverse_vowels.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (("bcd",), "bcd"),
    (("ab",), "ab"),
    (("ba",), "ba"),
    (("aA",), "Aa"),
    (("aeiou",), "uoiea"),
    (("a.b,e 1U",), "U.b,e 1a"),
]


def reference(text):
    vowels = set("aeiouAEIOU")
    found = [c for c in text if c in vowels]
    return "".join(found.pop() if c in vowels else c for c in text)


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.reverseVowels(*args)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    # test wydajnościowy
    t_idx = len(CASES) + 1
    random.seed(42)
    text = "".join(random.choice("abcdefghijklmnopqrstuvwxyzAEIOU") for _ in range(3 * 10**5))
    expected = reference(text)
    start = time.perf_counter()
    try:
        got = s.reverseVowels(text)
    except Exception as e:
        print(f"test_{t_idx}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t_idx}: FAIL  zły wynik na dużym wejściu")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t_idx}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n²)")
            failed += 1
        else:
            print(f"test_{t_idx}: OK  ({elapsed:.3f}s)")

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
