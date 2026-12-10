"""
LC 443 — String Compression — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-12-10: nowe zadanie (powtórka nr 3 dla LC 80), wzorzec 1 (tablice +
two pointers).

Cel każdego przypadku:
- test_1: ["a"] * 100 — liczba z zerem w środku; łapie zapis cyfr przez
  `count % 10` w złej kolejności albo pomijanie zer.
- test_2: ["a","a","b","b","a","a"] — ta sama litera wraca później; łapie
  zliczanie słownikiem / `Counter` (całe wystąpienia zamiast serii).
- test_3: ["a","b","c"] — same serie długości 1; łapie dopisywanie "1".
- test_4: ["a","a","a","b"] — ostatnia seria długości 1 po dłuższej;
  łapie pominięcie ostatniej serii (stan po pętli) i zapis liczby „1”.
- test_5: ["b"] * 12 + ["c"] * 3 — zapis dogania odczyt (dwie cyfry przy
  12 znakach); łapie nadpisanie znaków, których jeszcze nie przeczytano,
  i zwracanie `len(chars)` zamiast pozycji zapisu.
- test_6 (perf): 3·10^5 znaków, krótkie losowe serie; `pop`/`insert`/`del` w środku
  listy albo budowanie nowego napisu i sklejanie wycinków to O(n²).
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "string_compression.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def reference(chars):
    out, i = [], 0
    while i < len(chars):
        j = i
        while j < len(chars) and chars[j] == chars[i]:
            j += 1
        out.append(chars[i])
        if j - i > 1:
            out.extend(str(j - i))
        i = j
    return out


CASES = [
    ["a"] * 100,
    ["a", "a", "b", "b", "a", "a"],
    ["a", "b", "c"],
    ["a", "a", "a", "b"],
    ["b"] * 12 + ["c"] * 3,
]
EXPECTED = [
    ["a", "1", "0", "0"],
    ["a", "2", "b", "2", "a", "2"],
    ["a", "b", "c"],
    ["a", "3", "b"],
    ["b", "1", "2", "c", "3"],
]
for c, e in zip(CASES, EXPECTED):
    assert reference(c) == e, (c, e, reference(c))


def _check(chars, expected):
    arg = list(chars)
    got = Solution().compress(arg)
    ok = got == len(expected) and arg[:got] == expected
    return ok, got, (arg[:got] if isinstance(got, int) else arg)


def run():
    failed = 0
    signal.signal(signal.SIGALRM, _on_alarm)
    for i, (chars, expected) in enumerate(zip(CASES, EXPECTED), 1):
        signal.alarm(2)
        try:
            ok, got, prefix = _check(chars, expected)
        except _Timeout:
            print(f"test_{i}: FAIL  TIMEOUT (>2s) — pętla się nie kończy")
            failed += 1
            continue
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}  chars={chars!r}")
            failed += 1
            continue
        finally:
            signal.alarm(0)
        if ok:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}, chars[:got]={prefix!r}  expected={len(expected)}, {expected!r}  chars={chars!r}")
            failed += 1

    t = len(CASES) + 1
    rng = random.Random(443)
    chars = []
    while len(chars) < 3 * 10**5:
        chars.extend([rng.choice("abcdefghij")] * rng.choice([1, 2, 2, 3, 12]))
    expected = reference(chars)
    signal.alarm(20)
    start = time.perf_counter()
    try:
        ok, got, _ = _check(chars, expected)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>20s) — prawdopodobnie O(n²)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if not ok:
            print(f"test_{t}: FAIL  zły wynik (got={got!r}, expected={len(expected)})")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n²)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
