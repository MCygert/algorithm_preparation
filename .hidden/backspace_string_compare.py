"""
LC 844 — Backspace String Compare — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: "bxj##tw" vs "bxo#j##tw" — kilka '#' pod rząd, kasowanie
  sięga przez inne kasowania; łapie liczenie tylko jednego '#' naraz.
- test_2: "a##c" vs "#a#c" — '#' na pustym tekście; łapie błąd / ujemny
  indeks przy kasowaniu, gdy nie ma czego kasować.
- test_3: "a" vs "aa" — jeden napis kończy się wcześniej; łapie czytanie
  s[-1] po wyczerpaniu napisu (cicho zwraca ostatni znak zamiast „nic”).
- test_4: "bbbextm" vs "bbb#extm" — różnią się jednym skasowanym znakiem
  na początku; łapie porównanie tylko końcówek.
- test_5: "nzp#o#g" vs "b#nzp#o#g" — pierwszy znak skasowany w jednym
  napisie; łapie off-by-one na początku napisu (indeks 0).
- test_6: "ac" vs "ab#c" — tekst przed '#' zostaje; łapie porównywanie
  tylko części po ostatnim '#'. (dodany 2026-10-14 po pierwszej próbie)
- test_7: "xy#z" vs "z" — jak wyżej, w drugą stronę.
- test_8: "#a" vs "a" — '#' na samym początku napisu też musi zniknąć;
  łapie rozwiązania, które przy indeksie 0 zostawiają '#' w tekście.
  (dodany 2026-10-14 po drugiej próbie)
- test_9 (perf): napis długości 2·10^5 — długi prefiks liter, potem dużo
  '#'. Łapie tylko rażąco wolne rozwiązania — cięcie napisów O(n^2) przy
  tym rozmiarze w CPythonie jeszcze się mieści (sprawdzone: ~0.1–0.3s),
  więc złożoność oceniam osobno w review.
"""
import random
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "backspace_string_compare.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (("bxj##tw", "bxo#j##tw"), True),
    (("a##c", "#a#c"), True),
    (("a", "aa"), False),
    (("bbbextm", "bbb#extm"), False),
    (("nzp#o#g", "b#nzp#o#g"), True),
    (("ac", "ab#c"), True),
    (("xy#z", "z"), False),
    (("#a", "a"), True),
]


def reference(text):
    out = []
    for ch in text:
        if ch == "#":
            if out:
                out.pop()
        else:
            out.append(ch)
    return "".join(out)


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.backspaceCompare(*args)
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
    t = len(CASES) + 1
    random.seed(42)
    size = 200_000
    prefix = "".join(random.choice("ab") for _ in range(size * 3 // 5))
    a = prefix + "".join("#" + random.choice("ab") for _ in range((size - len(prefix)) // 2))
    b = reference(a)  # ten sam wynik, zero '#'
    expected = reference(a) == reference(b)
    start = time.perf_counter()
    try:
        got = s.backspaceCompare(a, b)
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  got={got!r}  expected={expected!r}")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n^2)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
