"""
LC 74 — Search a 2D Matrix — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: target = ostatni element macierzy; łapie `while left < right`
  albo `right = m * n` (przedział domknięty/półotwarty pomieszany).
- test_2: target = pierwszy element; łapie pominięcie indeksu 0.
- test_3: jeden wiersz, wiele kolumn; łapie zamianę `// cols` na `// rows`
  albo `% rows` (przeliczenie indeksu na wiersz/kolumnę).
- test_4: jedna kolumna, wiele wierszy; ta sama zamiana w drugą stronę.
- test_5: target pomiędzy końcem wiersza a początkiem następnego; łapie
  wybór wiersza po `row[0] <= target`, który potem szuka w złym wierszu,
  i zwracanie True po samym trafieniu w przedział wiersza.
- test_6, test_7: target mniejszy od wszystkich / większy od wszystkich; łapie
  wybór wiersza z indeksem -1 albo m (odczyt poza macierzą / ujemny indeks).
- test_8 (perf): macierz 1000 × 1000 i 2·10^4 zapytań; spłaszczenie
  macierzy przy każdym wywołaniu albo liniowe przejście to O(m · n)
  na zapytanie.
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "search_2d_matrix.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution

M = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]

CASES = [
    ((M, 60), True),
    ((M, 1), True),
    (([[1, 4, 6, 9, 12, 15]], 12), True),
    (([[1], [4], [6], [9], [12]], 9), True),
    ((M, 8), False),
    ((M, 0), False),
    ((M, 61), False),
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
            got = s.searchMatrix(*args)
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

    # test wydajnościowy: 1000 × 1000, wartości rosnące co 2 (parzyste są,
    # nieparzyste nie), 2·10^4 zapytań
    t = len(CASES) + 1
    rows = cols = 1000
    big = [[2 * (r * cols + c) for c in range(cols)] for r in range(rows)]
    rng = random.Random(74)
    queries = [rng.randint(-5, 2 * rows * cols + 5) for _ in range(2 * 10**4)]
    expected = [q % 2 == 0 and 0 <= q < 2 * rows * cols for q in queries]

    signal.alarm(20)
    start = time.perf_counter()
    try:
        got = [s.searchMatrix(big, q) for q in queries]
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>20s) — prawdopodobnie O(m · n) na zapytanie")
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
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(m · n) na zapytanie")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
