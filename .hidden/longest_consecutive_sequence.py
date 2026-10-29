"""
LC 128 — Longest Consecutive Sequence — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Zadanie celowane (krok 2):
- „Warunek stopu pętli → pętla nieskończona” (licznik 4) — każdy przypadek ma limit
  czasu; pętla, która się nie kończy, daje FAIL (TIMEOUT) zamiast zawieszenia.
- „Wskaźnik / przejście bez rozróżnienia, czy element jest już obejrzany” (licznik 3) —
  liczenie ciągu od każdego elementu, także ze środka ciągu, daje O(n^2) (test_7).

Cel każdego przypadku:
- test_1: [1, 2, 2, 3, 3, 3, 4] — duplikaty w środku ciągu; łapie sortowanie,
  które przy równych sąsiadach zeruje albo podbija licznik.
- test_2: [-3, -1, -2, 5, 6] — liczby ujemne.
- test_3: [9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6] — dwa ciągi, dłuższy (3..9) nie jest
  pierwszy w tablicy; łapie zwracanie pierwszego zamiast najdłuższego.
- test_4: [10**9, -10**9, 0] — wartości skrajne; łapie tablicę zliczeń
  indeksowaną wartością (rozmiar max − min).
- test_5: list(range(10, 0, -1)) — cały ciąg malejąco; łapie liczenie tylko „w prawo”
  od pierwszego elementu tablicy.
- test_6: [0, -1] — ciąg z dwóch elementów od większego; łapie off-by-one w długości.
- test_7 (perf): n = 10^5, jeden długi ciąg w losowej kolejności (+ duplikaty) —
  liczenie ciągu od każdego elementu to O(n^2).
"""
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "longest_consecutive_sequence.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 2, 2, 3, 3, 3, 4],), 4),
    (([-3, -1, -2, 5, 6],), 3),
    (([9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6],), 7),
    (([10**9, -10**9, 0],), 1),
    ((list(range(10, 0, -1)),), 10),
    (([0, -1],), 2),
]


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def run():
    s, failed = Solution(), 0
    signal.signal(signal.SIGALRM, _on_alarm)

    for i, (args, expected) in enumerate(CASES, 1):
        signal.alarm(2)
        try:
            got = s.longestConsecutive(list(args[0]))
        except _Timeout:
            print(f"test_{i}: FAIL  TIMEOUT (>2s) — pętla się nie kończy  args={args!r}")
            failed += 1
            continue
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        finally:
            signal.alarm(0)
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    # test wydajnościowy
    t = len(CASES) + 1
    random.seed(42)
    n = 100_000
    base = random.randint(-10**9, 10**9 - n)
    nums = list(range(base, base + n)) + [base + random.randrange(n) for _ in range(n // 10)]
    random.shuffle(nums)
    expected = n
    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.longestConsecutive(list(nums))
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n^2) albo pętla nieskończona")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  zły wynik (got={got}, expected={expected})")
            failed += 1
        elif elapsed > 2.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(n^2)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
