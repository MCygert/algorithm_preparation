"""
LC 202 — Happy Number — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Zadanie celowane (krok 2): „Warunek stopu pętli oparty na równości (`!=`)
zamiast na tym, co naprawdę gwarantuje koniec → pętla nieskończona”.
Każdy przypadek ma limit 2 s — pętla nieskończona = FAIL (TIMEOUT), nie zawieszenie.

Cel każdego przypadku:
- test_1: 4 — sam leży w cyklu (4 → 16 → 37 → ... → 4); pętla `while n != 1` bez
  wykrycia powtórki nigdy się nie kończy.
- test_2: 7 — jednocyfrowa i szczęśliwa; łapie skrót „jednocyfrowa ≠ 1 → False”.
- test_3: 116 — nieszczęśliwa, wchodzi w cykl dopiero po kilku krokach (nie od razu).
- test_4: 1111111 — siedem jedynek → 7 → szczęśliwa; długa liczba, krótka ścieżka.
- test_5: 2147483647 — górna granica (2^31 − 1), nieszczęśliwa.
- test_6: 100 — zera w środku/na końcu; łapie błędy rozkładu na cyfry (np. `while n > 9`).
- test_7 (perf): wszystkie n z [1, 200 000] — liczba szczęśliwych musi się zgadzać,
  całość < 5 s.
"""
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "happy_number.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    ((4,), False),
    ((7,), True),
    ((116,), False),
    ((1111111,), True),
    ((2147483647,), False),
    ((100,), True),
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
            got = s.isHappy(*args)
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
    upper, expected = 200_000, 29237
    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = sum(1 for n in range(1, upper + 1) if s.isHappy(n))
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  zły wynik (szczęśliwych w [1, {upper}]: got={got}, expected={expected})")
            failed += 1
        elif elapsed > 5.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 5.0s)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
