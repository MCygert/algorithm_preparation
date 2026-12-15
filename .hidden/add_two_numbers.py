"""
LC 2 — Add Two Numbers — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-12-15: mock interview, wzorzec 6 (linked list). Cele: przeniesienie
pozostałe po pętli (słaby punkt „stan po wyjściu z pętli”), listy różnej
długości, kolejność cyfr (najmniej znacząca pierwsza — „źle zrozumiana
treść”), `None.val` / `None.next` po wyczerpaniu krótszej listy.

Cel każdego przypadku:
- test_1: [5] + [5] → [0, 1]; łapie zgubione przeniesienie po pętli.
- test_2: [1, 8] + [0] → [1, 8]; łapie pętlę, która kończy się na
  krótszej liście i gubi resztę dłuższej.
- test_3: [9, 9] + [1] → [0, 0, 1]; przeniesienie przez resztę dłuższej
  listy i jeszcze jedno na końcu.
- test_4: [1, 2] + [3] → [4, 2] (21 + 3 = 24); łapie czytanie cyfr od
  przodu (12 + 3 = 15).
- test_5: [0] + [7, 3] → [7, 3]; krótsza lista jako pierwsza.
- test_6 (perf): listy po 100 cyfr (limit z treści) × 3000 dodawań.
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "add_two_numbers.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution
ListNode = _mod.ListNode


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def read(head, limit):
    out = []
    while head is not None and len(out) <= limit:
        out.append(head.val)
        head = head.next
    return out


def reference(a, b):
    n = int("".join(map(str, reversed(a)))) + int("".join(map(str, reversed(b))))
    return [int(c) for c in reversed(str(n))]


CASES = [
    ([5], [5], [0, 1]),
    ([1, 8], [0], [1, 8]),
    ([9, 9], [1], [0, 0, 1]),
    ([1, 2], [3], [4, 2]),
    ([0], [7, 3], [7, 3]),
]
for a_, b_, e in CASES:
    assert reference(a_, b_) == e, (a_, b_, e)


def run():
    s, failed = Solution(), 0
    signal.signal(signal.SIGALRM, _on_alarm)
    for i, (a, b, expected) in enumerate(CASES, 1):
        signal.alarm(2)
        try:
            got = read(s.addTwoNumbers(build(a), build(b)), len(a) + len(b) + 1)
        except _Timeout:
            print(f"test_{i}: FAIL  TIMEOUT (>2s)  l1={a!r}  l2={b!r}")
            failed += 1
            continue
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}  l1={a!r}  l2={b!r}")
            failed += 1
            continue
        finally:
            signal.alarm(0)
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  l1={a!r}  l2={b!r}")
            failed += 1

    t = len(CASES) + 1
    rng = random.Random(2)
    pairs = []
    for _ in range(3000):
        a = [rng.randrange(10) for _ in range(99)] + [rng.randrange(1, 10)]
        b = [rng.randrange(10) for _ in range(99)] + [rng.randrange(1, 10)]
        pairs.append((a, b))
    expected = [reference(a, b) for a, b in pairs]
    lists = [(build(a), build(b)) for a, b in pairs]
    signal.alarm(20)
    start = time.perf_counter()
    try:
        results = [s.addTwoNumbers(x, y) for x, y in lists]
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>20s)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        bad = sum(1 for r, e in zip(results, expected) if read(r, 202) != e)
        if bad:
            print(f"test_{t}: FAIL  zły wynik w {bad} wywołaniach")
            failed += 1
        elif elapsed > 3.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 3.0s)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
