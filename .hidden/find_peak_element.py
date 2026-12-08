"""
LC 162 — Find Peak Element — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-30: zadanie celowane, wzorzec 5 (binary search). Cele z sekcji 7
(aktywne, ≥ 3 razy):
- wskaźnik przesuwany zawsze / nigdy bez rozróżnienia (6×) — `mid` może być
  szczytem po jednej stronie porównania, a po drugiej nie; `mid - 1` po obu
  stronach gubi szczyt, `left = mid` daje pętlę nieskończoną;
- stan po wyjściu z pętli nieobsłużony (4×) — przy `left < right` odpowiedź
  to ostatni kandydat po pętli; `return -1` / `return mid` po pętli jest zły.
Treść wymaga O(log n), więc liniowe szukanie nie wystarczy.

Odpowiedzi może być kilka — sprawdzane jest, czy zwrócony indeks to szczyt.

Cel każdego przypadku:
- test_1: [1, 3, 2] — szczyt w środku, trafiony od razu jako `mid`; łapie
  `right = mid - 1`, gdy `nums[mid] > nums[mid + 1]` (szczyt odrzucony).
- test_2: [1, 2] — dwa elementy rosnąco; łapie `left = mid` przy
  `left < right` (TIMEOUT) i odczyt `nums[mid + 1]` poza tablicą.
- test_3: [3, 2, 1] — szczyt na indeksie 0; łapie szukanie tylko wśród
  elementów wewnętrznych (pętla od 1 do n - 2).
- test_4: [1, 2, 3, 4, 5] — szczyt na ostatnim indeksie; łapie `right =
  len(nums) - 2` i `return mid` po pętli zamiast ostatniego kandydata.
- test_5: [5, 1, 2, 3, 4] — szczyty tylko na obu końcach; łapie kierunek
  wybrany przez porównanie z `nums[mid - 1]` bez granic (`nums[-1]`).
- test_6: [1, 2, 1, 2, 1, 2, 1] — wiele szczytów; łapie zwracanie indeksu
  doliny albo `-1`.
- test_7 (perf): tablice 10^6 elementów (rosnąco do losowego szczytu,
  potem malejąco), 400 wywołań; liniowe szukanie / `max` to O(n).
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "find_peak_element.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


def is_peak(nums, i):
    if not isinstance(i, int) or not 0 <= i < len(nums):
        return False
    left = nums[i - 1] if i > 0 else float("-inf")
    right = nums[i + 1] if i < len(nums) - 1 else float("-inf")
    return left < nums[i] > right


CASES = [
    [1, 3, 2],
    [1, 2],
    [3, 2, 1],
    [1, 2, 3, 4, 5],
    [5, 1, 2, 3, 4],
    [1, 2, 1, 2, 1, 2, 1],
]


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def run():
    s, failed = Solution(), 0
    signal.signal(signal.SIGALRM, _on_alarm)

    for i, nums in enumerate(CASES, 1):
        signal.alarm(2)
        try:
            got = s.findPeakElement(list(nums))
        except _Timeout:
            print(f"test_{i}: FAIL  TIMEOUT (>2s) — pętla się nie kończy  nums={nums!r}")
            failed += 1
            continue
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}  nums={nums!r}")
            failed += 1
            continue
        finally:
            signal.alarm(0)
        if is_peak(nums, got):
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r} (nie jest szczytem)  nums={nums!r}")
            failed += 1

    t = len(CASES) + 1
    n = 10**6
    rng = random.Random(162)
    arrays = []
    for _ in range(5):
        p = rng.randrange(n)
        arrays.append(list(range(p + 1)) + list(range(p - 1, p - 1 - (n - p - 1), -1)))
    calls = arrays * 80
    signal.alarm(30)
    start = time.perf_counter()
    try:
        got = [s.findPeakElement(a) for a in calls]
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>30s) — prawdopodobnie O(n) na wywołanie albo pętla się nie kończy")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        bad = [g for g, a in zip(got, calls) if not is_peak(a, g)]
        if bad:
            print(f"test_{t}: FAIL  zły wynik w {len(bad)} wywołaniach (np. got={bad[0]!r})")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n) na wywołanie")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
