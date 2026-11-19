"""
LC 704 — Binary Search — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-19: zadanie pokazowe, wzorzec 5 (binary search).

Cel każdego przypadku:
- test_1: [1, 3, 5, 7], 1 — target na indeksie 0; łapie `> 0` / pominięcie
  lewego brzegu.
- test_2: [1, 3, 5, 7], 7 — target na ostatnim indeksie; łapie `while left < right`
  przy `right = len - 1` (ostatni kandydat niesprawdzony) i `right = len` z `<=`.
- test_3: [2, 4, 6], 1 — mniejszy od wszystkich → -1; łapie wyjście poza lewy brzeg.
- test_4: [2, 4, 6], 7 — większy od wszystkich → -1; łapie `IndexError` za prawym
  brzegiem.
- test_5: [1, 2], 2 — dwa elementy; łapie `left = mid` (bez `+ 1`) → pętla
  nieskończona, bo `mid` zostaje równe `left`.
- test_6: [1, 3, 5, 7, 9], 4 — brak w środku → -1; łapie pętlę nieskończoną
  przy `right = mid` z warunkiem `<=`.
- test_7 (perf): n = 10^6, 2·10^4 zapytań — przeszukiwanie liniowe (pętla, `in`,
  `index`) to O(n) na zapytanie; treść wymaga O(log n).
"""
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "binary_search.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 3, 5, 7], 1), 0),
    (([1, 3, 5, 7], 7), 3),
    (([2, 4, 6], 1), -1),
    (([2, 4, 6], 7), -1),
    (([1, 2], 2), 1),
    (([1, 3, 5, 7, 9], 4), -1),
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
            got = s.search(*args)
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

    # test wydajnościowy: parzyste liczby, zapytania o obecne i nieobecne (nieparzyste)
    t = len(CASES) + 1
    n = 1_000_000
    big = list(range(0, 2 * n, 2))
    queries = [(q, q // 2 if q % 2 == 0 else -1) for q in range(2 * n - 20_000, 2 * n)]

    def _perf():
        for q, exp in queries:
            got = s.search(big, q)
            if got != exp:
                return (q, got, exp)
        return None

    signal.alarm(10)
    start = time.perf_counter()
    try:
        wrong = _perf()
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n) na zapytanie")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if wrong:
            print(f"test_{t}: FAIL  zły wynik  target={wrong[0]}  got={wrong[1]!r}  expected={wrong[2]!r}")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n) na zapytanie")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
