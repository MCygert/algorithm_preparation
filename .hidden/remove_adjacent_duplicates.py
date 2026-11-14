"""
LC 1047 — Remove All Adjacent Duplicates In String — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-13: zadanie celowane, wzorzec 4 (stack). Cele z sekcji 7:
łatanie objawu specjalnym przypadkiem (4×, aktywny) i usuwanie/wstawianie
w środku listy → O(n²) (4×, aktywny).

Cel każdego przypadku:
- test_1: "abba" — po usunięciu "bb" stykają się "a" i "a"; łapie jedno
  przejście, które porównuje tylko sąsiadów z oryginalnego napisu.
- test_2: "aaa" — nieparzysta liczba równych; łapie usuwanie całej grupy
  równych znaków zamiast par.
- test_3: "aab" — para na samym początku, potem znak bez pary; łapie odczyt
  ostatniego zachowanego znaku, gdy nic nie zostało (`IndexError` / `x[-1]`).
- test_4: "baab" — kaskada do pustego wyniku od środka; łapie zatrzymanie
  po pierwszym usunięciu.
- test_5: "abccbaab" — kaskada do pustego, potem nowy fragment; łapie stan
  nieodbudowany po opróżnieniu (łatka typu „jeśli puste → zacznij od nowa”).
- test_6: "abcddcbe" — kaskada w środku, znaki na brzegach zostają; łapie
  zgubienie znaku przed albo po kaskadzie.
- test_7 (perf): 10^5 znaków, losowa połowa bez sąsiednich powtórzeń + jej
  odwrócenie — wynik pusty, ale naiwne „szukaj pary i usuń, od nowa” robi
  5·10^4 rund po O(n) → O(n²).
"""
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "remove_adjacent_duplicates.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (("abba",), ""),
    (("aaa",), "a"),
    (("aab",), "b"),
    (("baab",), ""),
    (("abccbaab",), "ab"),
    (("abcddcbe",), "ae"),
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
            got = s.removeDuplicates(*args)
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

    # test wydajnościowy: połowa bez dwóch równych sąsiadów + jej odwrócenie
    # → wszystko znika od środka, jedna para na rundę w wersji naiwnej.
    t = len(CASES) + 1
    rng = random.Random(1047)
    letters = "abcdefghijklmnopqrstuvwxyz"
    half = [rng.choice(letters)]
    while len(half) < 50_000:
        c = rng.choice(letters)
        if c != half[-1]:
            half.append(c)
    big = "".join(half) + "".join(reversed(half))
    expected = ""

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.removeDuplicates(big)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n^2)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  zły wynik  got={got[:20]!r}...  expected={expected!r}")
            failed += 1
        elif elapsed > 2.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(n^2)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
