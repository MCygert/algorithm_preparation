"""
LC 392 — Is Subsequence — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: ("aa", "ab") — sprawdzanie `c in t` dla każdego znaku osobno
  (bez przesuwania pozycji w t) zalicza drugie „a” tym samym znakiem.
- test_2: ("acb", "abc") — wszystkie znaki są w t, ale w złej kolejności;
  łapie porównanie zbiorów / liczności.
- test_3: ("abc", "abc") — dopasowanie kończy się dokładnie na ostatnim znaku
  obu napisów; łapie odczyt za końcem i warunek `<` vs `<=`.
- test_4: ("b", "abc") — jedyne dopasowanie nie jest na indeksie 0; łapie
  zakończenie po pierwszym niedopasowaniu.
- test_5: ("aaa", "aa") — s dłuższe niż t; łapie odczyt t za końcem.
- test_6: ("ab", "baab") — pierwsze „b” w t trzeba pominąć, bo jest przed „a”.
- test_7 (perf): t ma 10^6 znaków, s ma 10^4 — wycinanie `t = t[i+1:]`
  albo szukanie od początku t dla każdego znaku s to O(|s|·|t|).
  (Większe niż ograniczenia LC — odpowiednik follow-upu z wieloma s.)
"""
import random
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "is_subsequence.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (("aa", "ab"), False),
    (("acb", "abc"), False),
    (("abc", "abc"), True),
    (("b", "abc"), True),
    (("aaa", "aa"), False),
    (("ab", "baab"), True),
]


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.isSubsequence(*args)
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
    t = "".join(random.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(10**6))
    picked = sorted(random.sample(range(10**6), 10**4))
    sub = "".join(t[i] for i in picked)
    start = time.perf_counter()
    try:
        got = s.isSubsequence(sub, t)
    except Exception as e:
        print(f"test_{t_idx}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got is not True:
            print(f"test_{t_idx}: FAIL  got={got!r}  expected=True")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t_idx}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(|s|·|t|)")
            failed += 1
        else:
            print(f"test_{t_idx}: OK  ({elapsed:.3f}s)")

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
