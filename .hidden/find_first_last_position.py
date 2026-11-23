"""
LC 34 — Find First and Last Position of Element in Sorted Array — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-23: zadanie celowane, wzorzec 5 (binary search). Cele z sekcji 7
(aktywne, ≥ 3 razy):
- źle zrozumiana treść (3×) — treść wymaga O(log n), więc „znajdź dowolne
  wystąpienie i rozszerzaj w lewo/prawo” jest O(n) przy długich seriach;
- warunek `while` sprawdza zmienną, której ciało nie zmienia (3×) — przy
  szukaniu granicy `left = mid` albo `right = mid` przy złym warunku pętli
  → przedział przestaje się zmniejszać, pętla nieskończona;
- wskaźnik przesuwany zawsze / nigdy bez rozróżnienia (4×) — po trafieniu
  w `target` trzeba dalej zawężać w jedną stronę, a nie kończyć albo
  przesuwać oba końce.

Cel każdego przypadku:
- test_1: [1, 1, 2, 3], 1 — seria na początku; łapie pominięcie indeksu 0
  i granicę lewą liczoną o jeden za daleko.
- test_2: [1, 2, 3, 3], 3 — seria na końcu; łapie `right = len(nums)` /
  `len(nums) - 1` pomieszane i odczyt poza tablicą.
- test_3, test_4: [1, 2] z target 2 i 1 — dwa elementy; łapie `left = mid`
  (mid = left, gdy zostały dwa) albo `right = mid` przy `left <= right`
  → przedział się nie zmniejsza, TIMEOUT (zależnie od wersji wywala się
  test_3 albo test_4; test_2 łapie to samo na dłuższej serii).
- test_5: [1, 3, 5], 4 — brak, wartość między elementami; łapie zwracanie
  pozycji wstawienia zamiast -1.
- test_6: [3, 4, 5], 0 i [3, 4, 5], 9 — poza zakresem z obu stron; łapie
  odczyt `nums[len(nums)]` / `nums[-1]` po pętli bez sprawdzenia granicy.
- test_8 (perf): 10^5 elementów, długie serie (w tym jedna na całą połowę
  tablicy), 2·10^4 zapytań; rozszerzanie od znalezionego elementu to O(n)
  na zapytanie.
"""
import importlib.util
import os
import random
import signal
import time
from bisect import bisect_left, bisect_right

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "find_first_last_position.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 1, 2, 3], 1), [0, 1]),
    (([1, 2, 3, 3], 3), [2, 3]),
    (([1, 2], 2), [1, 1]),
    (([1, 2], 1), [0, 0]),
    (([1, 3, 5], 4), [-1, -1]),
    (([3, 4, 5], 0), [-1, -1]),
    (([3, 4, 5], 9), [-1, -1]),
]


def reference(nums, target):
    lo, hi = bisect_left(nums, target), bisect_right(nums, target)
    return [lo, hi - 1] if lo < hi else [-1, -1]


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
            got = s.searchRange(*args)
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

    # test wydajnościowy: połowa tablicy to jedna wartość, druga połowa to
    # serie po 1000; zapytania o długą serię, krótkie serie i wartości
    # nieobecne
    t = len(CASES) + 1
    n = 10**5
    nums = [0] * (n // 2) + [1 + i // 1000 for i in range(n // 2)]
    rng = random.Random(34)
    queries = [0] * 5000 + [rng.randint(-3, 60) for _ in range(15000)]
    expected = [reference(nums, q) for q in queries]

    signal.alarm(20)
    start = time.perf_counter()
    try:
        got = [s.searchRange(nums, q) for q in queries]
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>20s) — prawdopodobnie O(n) na zapytanie albo pętla się nie kończy")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            k = next(k for k, (g, e) in enumerate(zip(got, expected)) if g != e)
            print(f"test_{t}: FAIL  zły wynik dla target={queries[k]}: got={got[k]!r} expected={expected[k]!r}")
            failed += 1
        elif elapsed > 2.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(n) na zapytanie")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
