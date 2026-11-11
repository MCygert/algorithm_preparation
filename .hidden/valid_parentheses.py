"""
LC 20 — Valid Parentheses — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: "]" — zaczyna się od zamykającego; łapie zdejmowanie z pustego stosu
  (`IndexError`) albo odczyt `stack[-1]` bez sprawdzenia, czy stos jest pusty.
- test_2: "(()" — zostaje niedomknięty nawias; łapie `return True` po pętli
  bez sprawdzenia, czy stos jest pusty.
- test_3: "){" — równa liczba otwierających i zamykających, zła kolejność;
  łapie liczniki zamiast stosu.
- test_4: "[(])" — liczniki per typ się zgadzają, przeplot zły; łapie trzy
  osobne liczniki.
- test_5: "{[()()]}" — głębokie zagnieżdżenie z sąsiadami; łapie porównanie
  tylko z pierwszym otwartym albo „pary sąsiednich znaków”.
- test_6: "())(" — licznik schodzi poniżej zera w środku i wraca do zera;
  łapie sprawdzanie licznika tylko na końcu.
- test_7 (perf): 2·10^5 znaków, głęboko zagnieżdżone — `while "()" in s:
  s = s.replace(...)` to O(n^2).
"""
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "valid_parentheses.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (("]",), False),
    (("(()",), False),
    (("){",), False),
    (("[(])",), False),
    (("{[()()]}",), True),
    (("())(",), False),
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
            got = s.isValid(*args)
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

    # test wydajnościowy: 2·10^5 znaków — 10^5 poziomów zagnieżdżenia z trzech
    # typów nawiasów, na końcu jeden zły znak; trzeba dojść do końca, żeby
    # odpowiedzieć False.
    t = len(CASES) + 1
    pairs = {"(": ")", "[": "]", "{": "}"}
    random_types = ("([{" * 33_334)[:100_000]
    big = random_types + "".join(pairs[c] for c in reversed(random_types))
    big = big[:-1] + "]"   # ostatni znak zamyka zły typ (pierwszy to "(")
    expected = False

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.isValid(big)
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
