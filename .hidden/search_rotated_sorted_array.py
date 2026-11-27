"""
LC 33 — Search in Rotated Sorted Array — HIDDEN TESTS (mock interview)
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-27: mock interview, wzorzec 5 (binary search). Przy okazji sprawdza
aktywny słaby punkt „wskaźnik przesuwany zawsze / nigdy” (5×) i warunek
pętli spójny z ruchem wskaźników.

Cel każdego przypadku:
- test_1: [3, 1], 1 — dwa elementy, `mid == left`; łapie wybór posortowanej
  połowy przez `nums[left] < nums[mid]` zamiast `<=` (przy mid == left
  lewa „połowa” to jeden element i jest posortowana).
- test_2: [3, 1], 3 — to samo, cel na lewym końcu.
- test_3: [5, 1, 3], 5 — cel na początku, `mid` w dolnej części; łapie
  sprawdzanie zakresu tylko po jednej stronie (`target <= nums[mid]`
  zamiast `nums[left] <= target < nums[mid]`).
- test_4: [5, 1, 3], 3 — cel na końcu prawej posortowanej połowy; łapie
  zakres prawej połowy bez `<= nums[right]`.
- test_5: [4, 5, 6, 7, 8, 1, 2, 3], 8 — cel tuż przed obrotem; łapie
  przeszukanie złej połowy, gdy cel jest największym elementem.
- test_6–9: [6, 7, 1, 2, 3, 4, 5], 0 / 9 / 5 / 6 — brak poniżej i powyżej
  zakresu, ostatni i pierwszy indeks; łapie pętlę bez wyjścia i -1 zwracane
  za wcześnie.
- test_10 (perf): 5·10^5 elementów, różne obroty, 2·10^4 zapytań; liniowe
  szukanie (`nums.index`, pętla) albo szukanie pivota liniowo to O(n).
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "search_rotated_sorted_array.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def _cases(call, cases):
    failed = 0
    signal.signal(signal.SIGALRM, _on_alarm)
    for i, (args, expected) in enumerate(cases, 1):
        signal.alarm(2)
        try:
            got = call(*args)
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
    return failed


def _perf(t, fn, expected, limit, slow_msg):
    signal.alarm(30)
    start = time.perf_counter()
    try:
        got = fn()
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>30s) — {slow_msg}")
        return 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        return 1
    finally:
        signal.alarm(0)
    elapsed = time.perf_counter() - start
    if got != expected:
        k = next((i for i, (g, e) in enumerate(zip(got, expected)) if g != e), None) if isinstance(got, list) else None
        detail = f"pierwszy zły: got={got[k]!r} expected={expected[k]!r}" if k is not None else f"got={got!r} expected={expected!r}"
        print(f"test_{t}: FAIL  zły wynik ({detail})")
        return 1
    if elapsed > limit:
        print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > {limit}s) — {slow_msg}")
        return 1
    print(f"test_{t}: OK  ({elapsed:.3f}s)")
    return 0


def reference(nums, target):
    return nums.index(target) if target in nums else -1


CASES = [
    (([3, 1], 1), 1),
    (([3, 1], 3), 0),
    (([5, 1, 3], 5), 0),
    (([5, 1, 3], 3), 2),
    (([4, 5, 6, 7, 8, 1, 2, 3], 8), 4),
    (([6, 7, 1, 2, 3, 4, 5], 0), -1),
    (([6, 7, 1, 2, 3, 4, 5], 9), -1),
    (([6, 7, 1, 2, 3, 4, 5], 5), 6),
    (([6, 7, 1, 2, 3, 4, 5], 6), 0),
]
for (a, t), e in CASES:
    assert reference(a, t) == e, (a, t, e)


def run():
    s = Solution()
    failed = _cases(s.search, CASES)
    n = 5 * 10**5
    base = list(range(0, 2 * n, 2))
    rng = random.Random(33)
    arrays = []
    for _ in range(10):
        r = rng.randrange(n)
        arrays.append(base[r:] + base[:r])
    queries = []
    for i in range(2 * 10**4):
        a = arrays[i % 10]
        q = rng.choice([rng.randrange(-5, 2 * n + 5), a[0], a[-1], a[rng.randrange(n)]])
        queries.append((a, q))
    expected = []
    for a, q in queries:
        if q % 2 or not 0 <= q < 2 * n:
            expected.append(-1)
        else:
            shift = (n - a[0] // 2) % n  # position of value 0 in a
            expected.append((q // 2 + shift) % n)
    failed += _perf(len(CASES) + 1, lambda: [s.search(a, q) for a, q in queries], expected, 1.0,
                    "prawdopodobnie O(n) na zapytanie")
    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
