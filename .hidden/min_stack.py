"""
LC 155 — Min Stack — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: push 2, 1, 1, pop, getMin — duplikat minimum; łapie zapamiętywanie
  minimum tylko przy ścisłym `<` (po zdjęciu jednej jedynki minimum znika,
  choć druga jedynka nadal leży na stosie).
- test_2: push 3, 1, pop, getMin — zdjęcie bieżącego minimum; łapie jedną
  zmienną `self.min`, która po `pop` nie wraca do poprzedniej wartości.
- test_3: rosnące, potem malejące, zdejmowanie do dna z `getMin` po każdym
  kroku; łapie odtwarzanie minimum tylko o jeden poziom wstecz.
- test_4: same ujemne i zero; łapie wartość startową minimum `0` albo
  sprawdzanie `if self.min` (0 traktowane jak „brak”).
- test_5: opróżnienie do zera i ponowne zapełnianie; łapie minimum, które
  zostaje po pustym stosie (stare minimum mniejsze od nowych elementów).
- test_6 (perf): 2·10^5 operacji, losowe push / pop / top / getMin na
  stosie do ~10^5 elementów; `min(self.stack)` w `getMin` albo
  przeliczanie minimum po `pop` to O(n) na operację → O(n^2).
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "min_stack.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
MinStack = _mod.MinStack


def execute(ops, args):
    out, obj = [], None
    for op, a in zip(ops, args):
        if op == "MinStack":
            obj = MinStack(*a)
            out.append(None)
        else:
            out.append(getattr(obj, op)(*a))
    return out


def reference(ops, args):
    out, stack = [], []
    for op, a in zip(ops, args):
        if op == "MinStack":
            out.append(None)
        elif op == "push":
            m = a[0] if not stack else min(a[0], stack[-1][1])
            stack.append((a[0], m))
            out.append(None)
        elif op == "pop":
            stack.pop()
            out.append(None)
        elif op == "top":
            out.append(stack[-1][0])
        else:
            out.append(stack[-1][1])
    return out


CASES = [
    (
        ["MinStack", "push", "push", "push", "pop", "getMin", "top"],
        [[], [2], [1], [1], [], [], []],
        [None, None, None, None, None, 1, 1],
    ),
    (
        ["MinStack", "push", "push", "getMin", "pop", "getMin", "top"],
        [[], [3], [1], [], [], [], []],
        [None, None, None, 1, None, 3, 3],
    ),
    (
        ["MinStack", "push", "push", "push", "push", "push",
         "getMin", "pop", "getMin", "pop", "getMin", "pop", "getMin", "pop", "getMin"],
        [[], [5], [6], [4], [7], [2], [], [], [], [], [], [], [], [], []],
        [None, None, None, None, None, None, 2, None, 4, None, 4, None, 5, None, 5],
    ),
    (
        ["MinStack", "push", "push", "push", "getMin", "pop", "getMin", "top"],
        [[], [0], [-1], [-5], [], [], [], []],
        [None, None, None, None, -5, None, -1, -1],
    ),
    (
        ["MinStack", "push", "push", "pop", "pop", "push", "push", "getMin", "top"],
        [[], [-10], [-20], [], [], [8], [9], [], []],
        [None, None, None, None, None, None, None, 8, 9],
    ),
]


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def run():
    failed = 0
    signal.signal(signal.SIGALRM, _on_alarm)

    for i, (ops, args, expected) in enumerate(CASES, 1):
        signal.alarm(2)
        try:
            got = execute(ops, args)
        except _Timeout:
            print(f"test_{i}: FAIL  TIMEOUT (>2s)  ops={ops!r}")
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
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  ops={ops!r}  args={args!r}")
            failed += 1

    # test wydajnościowy: najpierw 10^5 push malejąco (każdy nowy to minimum),
    # potem 10^5 losowych operacji (pop/top/getMin/push) na tym stosie
    t = len(CASES) + 1
    rng = random.Random(155)
    ops, args, size = ["MinStack"], [[]], 0
    for v in range(10**5, 0, -1):
        ops.append("push")
        args.append([v])
        size += 1
    for _ in range(10**5):
        r = rng.random()
        if size > 1 and r < 0.3:
            ops.append("pop")
            args.append([])
            size -= 1
        elif r < 0.45:
            ops.append("push")
            args.append([rng.randint(-2**31, 2**31 - 1)])
            size += 1
        elif r < 0.6:
            ops.append("top")
            args.append([])
        else:
            ops.append("getMin")
            args.append([])
    expected = reference(ops, args)

    signal.alarm(15)
    start = time.perf_counter()
    try:
        got = execute(ops, args)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>15s) — prawdopodobnie O(n) na operację")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            first = next(k for k, (g, e) in enumerate(zip(got, expected)) if g != e)
            print(f"test_{t}: FAIL  zły wynik w operacji #{first} ({ops[first]}): got={got[first]!r} expected={expected[first]!r}")
            failed += 1
        elif elapsed > 2.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(n) na operację")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
