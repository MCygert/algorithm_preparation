"""
LC 680 — Valid Palindrome II — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Rozgrzewka 2026-11-06: nowe zadanie (powtórka nr 3 dla LC 11), wzorzec 1 (tablice + two pointers).

Cel każdego przypadku:
- test_1: usunąć trzeba pierwszy znak — łapie sprawdzanie tylko pominięcia z prawej.
- test_2: usunąć trzeba ostatni znak — łapie sprawdzanie tylko pominięcia z lewej.
- test_3: przy pierwszej niezgodności oba pominięcia wyglądają lokalnie dobrze, ale działa tylko
  jedno — łapie wybór jednej strony po porównaniu sąsiednich znaków zamiast sprawdzenia obu.
- test_4: dwie niezgodności — łapie zezwolenie na więcej niż jedno usunięcie.
- test_5: niezgodność w środku, potem dalsza niezgodność — łapie „po pominięciu już nie sprawdzam”.
- test_6: dwa znaki różne — łapie ujemny indeks / wyjście poza zakres przy krótkim napisie.
- test_7: dwa usunięcia po tej samej stronie — łapie pominięcie bez zapisania, że usunięcie już wykorzystane
  (dopisany 2026-11-06 po luce w testach).
- test_8: lokalnie pasują oba pominięcia, a dobre jest tylko prawe — łapie wybór strony po jednym
  porównaniu (dopisany 2026-11-06 po luce w testach).
- test_9 (perf): len(s) = 10^5 — usuwanie każdego znaku po kolei i sprawdzanie całości to O(n²).
"""
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "valid_palindrome_ii.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution

CASES = [
    (("deeee",), True),
    (("eeeed",), True),
    (("ebcbbececabbacecbbcbe",), True),
    (("abcda",), False),
    (("tebbem",), False),
    (("ab",), True),
    (("ababb",), False),
    (("abcbab",), True),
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
            got = s.validPalindrome(*args)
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
    half = "".join(random.choice("ab") for _ in range(50_000))
    text = "z" + half + half[::-1]  # palindrom po usunięciu pierwszego znaku
    expected = True

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.validPalindrome(text)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n²)")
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
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(n²)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
