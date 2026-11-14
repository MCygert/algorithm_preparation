"""
LC 150 — Evaluate Reverse Polish Notation — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Mock interview 2026-11-14, wzorzec 4 (stack).

Cel każdego przypadku:
- test_1: odejmowanie, gdzie kolejność argumentów zmienia wynik — łapie `b - a` zamiast `a - b`.
- test_2: dzielenie, gdzie kolejność argumentów zmienia wynik (2 / 8 = 0) — łapie odwrócone argumenty.
- test_3: ujemny wynik dzielenia z resztą (7 / -2 = -3) — łapie `//` (podłoga daje -4).
- test_4: ujemna dzielna (-7 / 2 = -3) — j.w., z drugiej strony.
- test_5: liczby wielocyfrowe i ujemne tokeny w środku wyrażenia — łapie rozpoznawanie
  operatora po pierwszym znaku (`"-3"` jako minus).
- test_6: długie wyrażenie z głęboko zagnieżdżonymi operacjami — łapie liczenie tylko
  dwóch ostatnich liczb / gubienie wyniku pośredniego.
- test_7 (perf): 10^5 tokenów, najpierw wszystkie liczby, potem operatory — łapie
  szukanie operatora i usuwanie elementów ze środka listy (O(n²)).
"""
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "evaluate_rpn.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution

CASES = [
    ((["1", "4", "-"],), -3),
    ((["2", "8", "/"],), 0),
    ((["7", "-2", "/"],), -3),
    ((["-7", "2", "/"],), -3),
    ((["100", "-3", "-", "-20", "*", "7", "/"],), -294),
    ((["5", "1", "2", "+", "4", "*", "+", "3", "-", "2", "6", "-", "/"],), -3),
]


def _reference(tokens):
    st = []
    for t in tokens:
        if t in {"+", "-", "*", "/"}:
            b, a = st.pop(), st.pop()
            if t == "+":
                st.append(a + b)
            elif t == "-":
                st.append(a - b)
            elif t == "*":
                st.append(a * b)
            else:
                st.append(int(a / b))
        else:
            st.append(int(t))
    return st[0]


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
            got = s.evalRPN(list(args[0]))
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
    count = 50_001
    tokens = [str((i % 1000) + 1) for i in range(count)]
    tokens += ["+" if i % 2 == 0 else "-" for i in range(count - 1)]
    expected = _reference(tokens)

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.evalRPN(list(tokens))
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
