"""
LC 2958 — Length of Longest Subarray With at Most K Frequency — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-27: nowe zadanie (powtórka nr 2 dla LC 3), wzorzec 3 (sliding window).

Cel każdego przypadku:
- test_1: [1, 2, 1, 3, 1, 4], k=2 — przy przekroczeniu `left` ma wyrzucić
  tylko pierwszą jedynkę; łapie przeskok `left` za ostatnie wystąpienie
  (przeniesione z LC 3, działa tylko dla k=1).
- test_2: [1, 1, 2, 2, 1, 1], k=2 — dwa możliwe najlepsze okna; łapie
  zmniejszanie licznika złego elementu (`nums[right]` zamiast `nums[left]`).
- test_3: [3, 3, 3, 1, 2], k=1 — po skróceniu okno ma długość 1, potem rośnie;
  łapie `left = right` / kasowanie licznika w całości.
- test_4: [1, 2, 3, 4], k=1 — brak powtórek; łapie wynik aktualizowany
  tylko przy skracaniu okna (stan po pętli).
- test_5: [2, 2, 1, 2, 2, 1, 1, 1], k=3 — najlepsze okno w środku, potem
  krótsze; łapie wynik nadpisywany ostatnim oknem zamiast `max`.
- test_6 (perf): n = 10^5, wartości 1..50, k = 100; przeliczanie częstości
  okna od zera albo sprawdzanie każdego startu to O(n²).
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "longest_subarray_at_most_k_frequency.py")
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


def reference(nums, k):
    freq, left, best = {}, 0, 0
    for right, x in enumerate(nums):
        freq[x] = freq.get(x, 0) + 1
        while freq[x] > k:
            freq[nums[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


CASES = [
    (([1, 2, 1, 3, 1, 4], 2), 5),
    (([1, 1, 2, 2, 1, 1], 2), 4),
    (([3, 3, 3, 1, 2], 1), 3),
    (([1, 2, 3, 4], 1), 4),
    (([2, 2, 1, 2, 2, 1, 1, 1], 3), 6),
]
for (a, k), e in CASES:
    assert reference(a, k) == e, (a, k, e, reference(a, k))


def run():
    s = Solution()
    failed = _cases(s.maxSubarrayLength, CASES)
    rng = random.Random(2958)
    nums = [rng.randint(1, 50) for _ in range(10**5)]
    k = 100
    failed += _perf(len(CASES) + 1, lambda: s.maxSubarrayLength(nums, k), reference(nums, k), 1.0,
                    "prawdopodobnie O(n²)")
    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
