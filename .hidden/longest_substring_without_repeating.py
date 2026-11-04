"""
LC 3 — Longest Substring Without Repeating Characters — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Zadanie 2026-11-04, wzorzec 3 (sliding window, okno zmiennej długości).

Cel każdego przypadku:
- test_1: same różne znaki — łapie aktualizację wyniku tylko przy trafieniu na powtórkę.
- test_2: najdłuższy fragment kończy się na końcu napisu — łapie brak sprawdzenia po pętli.
- test_3: po powtórce fragment zaczyna się od środka, a nie od powtórzonego znaku — łapie
  czyszczenie całego okna przy powtórce.
- test_4: znak widziany wcześniej, ale już poza oknem — łapie cofanie lewego końca
  (`left = seen[c] + 1` bez `max`).
- test_5: spacja i znaki spoza liter — łapie założenie, że są tylko małe litery.
- test_6: powtórka dopiero daleko po starcie — łapie traktowanie znaku spoza okna jak powtórki.
- test_7: ten sam znak kilka razy z rzędu po wcześniejszym oknie — łapie nieaktualną pozycję
  znaku w słowniku po powtórce (dodany 2026-11-04, bo testy 1–6 tego nie łapały).
- test_8 (perf): 2 * 10^5 znaków, okno do 10^5 — szukanie w liście/wycinku, start od każdej
  pozycji albo przebudowa słownika przy każdej powtórce to O(n²). Alfabet szerszy niż na
  LeetCode celowo, żeby okno mogło być długie.
"""
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "longest_substring_without_repeating.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (("abcdefg",), 7),
    (("aabcd",), 4),
    (("dvdf",), 3),
    (("abba",), 2),
    ((" a1 !",), 4),
    (("tmmzuxt",), 5),
    (("abaac",), 2),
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
            got = s.lengthOfLongestSubstring(*args)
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
    n = 100_000
    text = "".join(chr(0x10000 + i) for i in range(n)) * 2
    expected = n

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.lengthOfLongestSubstring(text)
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
