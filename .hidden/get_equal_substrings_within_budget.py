"""
LC 1208 — Get Equal Substrings Within Budget — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: ("zzab", "aaab", 1) — najlepszy fragment kończy się na ostatnim
  indeksie; łapie górną granicę o jeden za małą i wynik zapisywany tylko przy
  przekroczeniu budżetu (stan po wyjściu z pętli).
- test_2: ("abc", "bcd", 3) — koszt równy budżetowi jest dozwolony; łapie
  `<` zamiast `<=`, a cały napis jest poprawny, więc budżet nie jest przekroczony.
- test_3: ("ba", "ab", 1) — koszt to wartość bezwzględna; bez `abs` koszty
  1 i -1 znoszą się i wychodzi 2.
- test_4: ("faab", "aaag", 4) — najlepszy fragment jest w środku, a oba końce
  są za drogie; łapie liczenie tylko od początku albo tylko od końca.
- test_5: ("abcxdef", "abcydef", 0) — jeden drogi znak w środku przy zerowym
  budżecie; lewy koniec musi przejść za niego.
- test_6: ("aaaaa", "bbbfa", 3) — koszty 1, 1, 1, 5, 0; drogi znak wymusza
  usunięcie kilku elementów naraz.
- test_7: ("krrgw", "zjxss", 19) — mieszane koszty 15, 8, 6, 12, 4; odpowiedź 2.
- test_8 (perf): n = 10^5, koszty na przemian 1 i 0 — liczenie kosztu każdego
  fragmentu od zera to O(n · długość), timeout.
"""
import importlib.util
import os
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "get_equal_substrings_within_budget.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution

CASES = [
    (("zzab", "aaab", 1), 2),
    (("abc", "bcd", 3), 3),
    (("ba", "ab", 1), 1),
    (("faab", "aaag", 4), 2),
    (("abcxdef", "abcydef", 0), 3),
    (("aaaaa", "bbbfa", 3), 3),
    (("krrgw", "zjxss", 19), 2),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.equalSubstring(*args)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    t_idx = len(CASES) + 1
    n, budget = 10**5, 25000
    first, second = "a" * n, "ba" * (n // 2)
    expected = 2 * budget + 1
    start = time.perf_counter()
    try:
        got = s.equalSubstring(first, second, budget)
    except Exception as e:
        print(f"test_{t_idx}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t_idx}: FAIL  got={got!r}  expected={expected!r}")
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
