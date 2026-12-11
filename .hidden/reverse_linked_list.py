"""
LC 206 — Reverse Linked List — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-12-11: zadanie pokazowe wzorca 6 (linked list). Cele: zgubiona
referencja do reszty listy, stara głowa bez `next = None` (cykl),
zwrócenie starej głowy zamiast nowej, przypadki brzegowe pustej i
jednoelementowej listy, budowanie nowej listy / tablicy zamiast
odwracania wskaźników.

Cel każdego przypadku:
- test_1: [1, 2] — dwa węzły; łapie cykl 1 <-> 2 (stara głowa dalej
  wskazuje na 2) i zwrócenie starej głowy (wynik [1]).
- test_2: [1, 2, 3] — trzy węzły; łapie zgubienie reszty listy przy
  nadpisaniu `next` przed jego zapamiętaniem (wynik [2, 1] albo [1]).
- test_3: [7, 7, 7, 7] — równe wartości; wynik musi mieć dokładnie 4
  węzły (cykl albo zgubiony węzeł widać po długości, nie po wartościach).
- test_4: [] — pusta lista; łapie `head.next` bez sprawdzenia `None`.
- test_5: tożsamość węzłów — wynik musi składać się z tych samych
  obiektów ListNode, co wejście (odwrócone wskaźniki, nie nowe węzły
  ani podmienione wartości). Wymóg treści: odwrócić listę.
- test_6 (perf): lista 5000 węzłów (limit z treści) × 400 odwróceń;
  limit rekurencji podniesiony do 10^4, żeby wersja rekurencyjna (poprawna
  na LeetCode) nie padała na domyślnym limicie 1000.
"""
import importlib.util
import os
import signal
import sys
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "reverse_linked_list.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution
sys.setrecursionlimit(10**4)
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


def nodes_of(head, limit):
    out = []
    while head is not None and len(out) <= limit:
        out.append(head)
        head = head.next
    return out


CASES = [[1, 2], [1, 2, 3], [7, 7, 7, 7], []]


def run():
    s, failed = Solution(), 0
    signal.signal(signal.SIGALRM, _on_alarm)
    for i, values in enumerate(CASES, 1):
        expected = list(reversed(values))
        signal.alarm(2)
        try:
            got_nodes = nodes_of(s.reverseList(build(values)), len(values))
        except _Timeout:
            print(f"test_{i}: FAIL  TIMEOUT (>2s)  values={values!r}")
            failed += 1
            continue
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}  values={values!r}")
            failed += 1
            continue
        finally:
            signal.alarm(0)
        got = [n.val for n in got_nodes]
        if got == expected:
            print(f"test_{i}: OK")
        else:
            extra = "  (lista dłuższa niż wejście — prawdopodobnie cykl)" if len(got) > len(values) else ""
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  values={values!r}{extra}")
            failed += 1

    # test_5: te same obiekty węzłów w odwróconej kolejności
    t = len(CASES) + 1
    original = nodes_of(build([1, 2, 3, 4]), 4)
    signal.alarm(2)
    try:
        got_nodes = nodes_of(s.reverseList(original[0]), 4)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>2s)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        if [id(n) for n in got_nodes] == [id(n) for n in reversed(original)] and \
                [n.val for n in got_nodes] == [4, 3, 2, 1]:
            print(f"test_{t}: OK")
        else:
            print(f"test_{t}: FAIL  wynik nie składa się z tych samych węzłów w odwróconej kolejności "
                  f"(nowe węzły albo podmienione wartości zamiast odwróconych wskaźników)")
            failed += 1
    finally:
        signal.alarm(0)

    # test_6: perf
    t += 1
    n, reps = 5000, 400
    heads = [build(list(range(n))) for _ in range(reps)]
    signal.alarm(20)
    start = time.perf_counter()
    try:
        results = [s.reverseList(h) for h in heads]
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>20s)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        bad = sum(1 for r in results if [x.val for x in nodes_of(r, n)] != list(range(n - 1, -1, -1)))
        if bad:
            print(f"test_{t}: FAIL  zły wynik w {bad} wywołaniach")
            failed += 1
        elif elapsed > 5.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 5.0s)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 2
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
