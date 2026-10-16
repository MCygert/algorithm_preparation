"""
LC 283 — Move Zeroes — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: [1, 2, 3] — brak zer; łapie rozwiązania, które psują tablicę,
  gdy nic nie trzeba przenosić (np. swap elementu z samym sobą źle liczony).
- test_2: [0, 0, 1] — zera pod rząd na początku; łapie pętle, które po
  przeniesieniu jednego zera przeskakują następne (usuwanie w trakcie
  iteracji po indeksach).
- test_3: [1, 0, 0] — zera już na końcu; łapie niepotrzebne przestawianie
  albo wyjście poza zakres.
- test_4: [-1, 0, -2, 0, 3] — liczby ujemne; kolejność niezerowych musi
  zostać zachowana (łapie sortowanie).
- test_5: [4, 0, 4, 0, 4, 1] — powtarzające się wartości niezerowe;
  łapie `remove(x)`/`index(x)` po wartości, które trafiają w zły element.
- test_6 (perf): n = 2·10^5, połowa zer — usuwanie/wstawianie w środku
  listy (`remove`, `pop(i)`, `insert`) w pętli to O(n^2).
- test_7 (reguła z treści): in-place — kod nie może przypisywać nowej
  listy do nums.
"""
import random
import re
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "move_zeroes.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 2, 3],), [1, 2, 3]),
    (([0, 0, 1],), [1, 0, 0]),
    (([1, 0, 0],), [1, 0, 0]),
    (([-1, 0, -2, 0, 3],), [-1, -2, 3, 0, 0]),
    (([4, 0, 4, 0, 4, 1],), [4, 4, 4, 1, 0, 0]),
]


def reference(nums):
    non_zero = [x for x in nums if x != 0]
    return non_zero + [0] * (len(nums) - len(non_zero))


def check(s, i, nums, expected):
    try:
        s.moveZeroes(nums)
    except Exception as e:
        print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
        return False
    if nums == expected:
        return True
    if len(expected) > 20:
        bad = next((j for j, (a, b) in enumerate(zip(nums, expected)) if a != b), None)
        print(f"test_{i}: FAIL  len={len(nums)} (expected {len(expected)}), pierwsza różnica na indeksie {bad}")
    else:
        print(f"test_{i}: FAIL  got nums={nums!r}  expected={expected!r}")
    return False


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        if check(s, i, list(args[0]), expected):
            print(f"test_{i}: OK")
        else:
            failed += 1

    # test wydajnościowy
    t = len(CASES) + 1
    random.seed(42)
    n = 200_000
    big = [0 if random.random() < 0.5 else random.randint(-10**9, 10**9) or 1 for _ in range(n)]
    expected = reference(big)
    start = time.perf_counter()
    ok = check(s, t, big, expected)
    elapsed = time.perf_counter() - start
    if not ok:
        failed += 1
    elif elapsed > 1.0:
        print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n^2)")
        failed += 1
    else:
        print(f"test_{t}: OK  ({elapsed:.3f}s)")

    # in-place
    t += 1
    with open(_target, encoding="utf-8") as f:
        source = f.read().split("CASES = [")[0]
    if re.search(r"\bnums\s*=(?!=)", source):
        print(f"test_{t}: FAIL  `nums = ...` tworzy nową listę — wynik musi być w oryginalnej (in-place)")
        failed += 1
    else:
        print(f"test_{t}: OK")

    total = len(CASES) + 2
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
