"""
LC 1456 — Maximum Number of Vowels in a Substring of Given Length — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: "bcdfgaei", k=3 — najlepsze okno na samym końcu; łapie off-by-one
  w zakresie pętli (ostatnie okno pominięte).
- test_2: "aeibcdfg", k=3 — najlepsze okno na samym początku; łapie porównywanie
  dopiero od drugiego okna.
- test_3: "bcdfghjy", k=2 — brak samogłosek, `y` to nie samogłoska.
- test_4: "aabbaa", k=2 — wypadająca samogłoska, wchodząca spółgłoska i odwrotnie;
  łapie licznik okna tylko zwiększany / zerowany zamiast korygowanego.
- test_5: "bcadfe", k=6 — k == len(s), jedno okno; łapie pętlę przesuwania,
  która wychodzi poza zakres albo pomija pierwsze okno.
- test_6: "abaebeiboibu", k=5 — gęsto przeplatane; łapie jedną zmienną
  jako licznik okna i maksimum naraz.
- test_7 (perf): len(s) = 10^5, k = 5 * 10^4 — liczenie każdego okna od zera
  to O(n · k) ≈ 2.5 · 10^9 operacji.
"""
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "max_vowels_substring.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (("bcdfgaei", 3), 3),
    (("aeibcdfg", 3), 3),
    (("bcdfghjy", 2), 0),
    (("aabbaa", 2), 2),
    (("bcadfe", 6), 2),
    (("abaebeiboibu", 5), 4),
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
            got = s.maxVowels(*args)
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
    n, k = 100_000, 50_000
    text = "".join(random.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(n))
    prefix = [0]
    for ch in text:
        prefix.append(prefix[-1] + (ch in "aeiou"))
    expected = max(prefix[i + k] - prefix[i] for i in range(n - k + 1))

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.maxVowels(text, k)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n · k)")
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
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(n · k)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
