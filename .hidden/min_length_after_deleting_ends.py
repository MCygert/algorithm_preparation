"""
LC 1750 — Minimum Length of String After Deleting Similar Ends — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-19: nowe zadanie (powtórka nr 3 dla LC 11), wzorzec 1.

Cel każdego przypadku:
- test_1: "aaa" — nieparzysta grupa równych; łapie stop przy `left == right`
  (prefiks "a" + sufiks "aa" usuwają wszystko → 0, a nie 1).
- test_2: "abbba" — po zdjęciu "a" zostaje "bbb"; to samo, ale w środku.
- test_3: "aba" — pojedynczy środkowy znak zostaje (prefiks i sufiks nie mogą
  się przecinać) → 1; łapie zjedzenie środka.
- test_4: "bccacb" — grupy różnej długości po obu stronach ("cc" vs "c");
  łapie zdejmowanie po jednym znaku z każdej strony naraz.
- test_5: "abca" — po jednej rundzie końce różne → 2; łapie brak stopu przy
  różnych końcach.
- test_6: "aaabccbaa" — prefiks "aaa", sufiks "aa", potem kaskada do 0;
  łapie wyjście poza zakres w wewnętrznych pętlach.
- test_7 (perf): 10^5 znaków, 5·10^4 warstw — łapie rozwiązania z wyraźnie
  gorszą złożonością (np. ponowne skanowanie całego napisu w każdej rundzie).
  Uwaga: wycinanie `s = s[i:j]` w każdej rundzie to formalnie O(n²), ale
  memcpy jest tak szybkie, że przy n = 10^5 mieści się w ~0.06s — ten test
  go NIE łapie; omówić w review, jeśli wystąpi.
"""
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "min_length_after_deleting_ends.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (("aaa",), 0),
    (("abbba",), 0),
    (("aba",), 1),
    (("bccacb",), 1),
    (("abca",), 2),
    (("aaabccbaa",), 0),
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
            got = s.minimumLength(*args)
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

    # test wydajnościowy: "abab...ab" + "baba...ba" → 5·10^4 warstw po jednym
    # znaku z każdej strony (środkowe "bb" znika razem), wynik 0.
    t = len(CASES) + 1
    big = "ab" * 25_000 + "ba" * 25_000
    expected = 0

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.minimumLength(big)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n^2)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  zły wynik  got={got!r}  expected={expected!r}")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n^2)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
