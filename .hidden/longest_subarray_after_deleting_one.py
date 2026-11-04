"""
LC 1493 — Longest Subarray of 1's After Deleting One Element — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: [1, 1, 0, 0, 1, 1, 1] — dwa zera obok siebie; grup jedynek nie wolno
  skleić przez usunięcie jednego elementu.
- test_2: [0, 1, 1, 0, 1] — zero na indeksie 0; łapie odczyt `nums[i - 1]`
  przy `i = 0`, który czyta ostatni element zamiast „nic”.
- test_3: [1, 0, 1, 1, 0] — zero na końcu; łapie odczyt za końcem i pominięcie
  ostatniej grupy po wyjściu z pętli.
- test_4: [1, 0] — jedna jedynka i jedno zero; wynik to 1, nie 0.
- test_5: [0, 1] — lustrzane do test_4.
- test_6: [0, 0, 1, 1, 1, 0, 0] — grupa otoczona zerami z obu stron; usunięcie
  zera nie łączy jej z niczym.
- test_7 (perf): n = 2·10^5, zera z prawdopodobieństwem 5% — usuwanie każdego
  zera po kolei i liczenie od nowa to O(liczba zer · n).
"""
import random
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "longest_subarray_after_deleting_one.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 1, 0, 0, 1, 1, 1],), 3),
    (([0, 1, 1, 0, 1],), 3),
    (([1, 0, 1, 1, 0],), 3),
    (([1, 0],), 1),
    (([0, 1],), 1),
    (([0, 0, 1, 1, 1, 0, 0],), 3),
]


def reference(nums):
    best, previous_run, current_run, saw_zero = 0, 0, 0, False
    for value in nums:
        if value == 1:
            current_run += 1
        else:
            saw_zero = True
            previous_run, current_run = current_run, 0
        best = max(best, previous_run + current_run)
    return best if saw_zero else len(nums) - 1


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.longestSubarray(list(args[0]))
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
    nums = [0 if random.random() < 0.05 else 1 for _ in range(2 * 10**5)]
    expected = reference(nums)
    start = time.perf_counter()
    try:
        got = s.longestSubarray(list(nums))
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
