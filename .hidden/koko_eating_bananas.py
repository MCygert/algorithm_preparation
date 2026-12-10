"""
LC 875 — Koko Eating Bananas — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-12-10: zadanie celowane, wzorzec 5 (binary search). Cel z sekcji 7
(aktywny, ≥ 3 razy):
- wskaźnik przesuwany zawsze / nigdy bez rozróżnienia (7×) — prędkość
  `mid`, przy której Koko zdąży, może być odpowiedzią (zostaje w
  przedziale), a prędkość za mała na pewno nie (wypada); `mid - 1` po
  stronie „zdąży” gubi odpowiedź, `left = mid` daje pętlę nieskończoną.
Przy okazji: zakres przeszukiwania (od 1, nie od 0 / min(piles)) i
zaokrąglenie godzin w górę (`p // k` zamiast w górę łapią test_1, test_6, test_7).

Cel każdego przypadku:
- test_1: [9], 2 — jedna kupka, odpowiedź 5; łapie `right = mid - 1`, gdy
  `mid` wystarcza (5 → przedział 1..4, żadna prędkość nie zdąży).
- test_2: [1, 1, 1, 1], 4 — odpowiedź 1; łapie dolną granicę 0 (dzielenie
  przez zero) i start od `min(piles)` zwiększony o 1.
- test_3: [3, 6, 7, 11], 27 — godzin tyle, ile bananów; odpowiedź 1,
  poniżej `min(piles)`; łapie dolną granicę `min(piles)`.
- test_4: [312884470], 312884469 — jedna ogromna kupka, h o jeden mniejsze
  niż liczba bananów, odpowiedź 2; łapie dolną granicę `min(piles)` /
  `max(piles)` i `right = mid - 1`.
- test_5: [805306368, 805306368, 805306368], 1000000000 — odpowiedź 3;
  łapie to samo przy kilku kupkach i duże sumy godzin.
- test_6: [1000000000], 2 — odpowiedź 500000000; łapie liniowe
  sprawdzanie prędkości od 1 albo od `max(piles)` w dół (TIMEOUT).
- test_7 (perf): 10^4 kupek do 10^9, 10 zapytań z różnym `h`; liniowe
  szukanie prędkości albo przeliczanie bez wyszukiwania binarnego.
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "koko_eating_bananas.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def reference(piles, h):
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if sum((p + mid - 1) // mid for p in piles) <= h:
            hi = mid
        else:
            lo = mid + 1
    return lo


CASES = [
    (([9], 2), 5),
    (([1, 1, 1, 1], 4), 1),
    (([3, 6, 7, 11], 27), 1),
    (([312884470], 312884469), 2),
    (([805306368, 805306368, 805306368], 1000000000), 3),
    (([1000000000], 2), 500000000),
]
for (p, h), e in CASES:
    assert reference(p, h) == e, (p, h, e, reference(p, h))


def run():
    s, failed = Solution(), 0
    signal.signal(signal.SIGALRM, _on_alarm)
    for i, (args, expected) in enumerate(CASES, 1):
        signal.alarm(2)
        try:
            got = s.minEatingSpeed(list(args[0]), args[1])
        except _Timeout:
            print(f"test_{i}: FAIL  TIMEOUT (>2s) — pętla się nie kończy albo liniowe szukanie prędkości  args={args!r}")
            failed += 1
            continue
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}  args={args!r}")
            failed += 1
            continue
        finally:
            signal.alarm(0)
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    t = len(CASES) + 1
    rng = random.Random(875)
    piles = [rng.randint(1, 10**9) for _ in range(10**4)]
    hs = [10**4 + rng.randrange(10**9) for _ in range(10)]
    expected = [reference(piles, h) for h in hs]
    signal.alarm(30)
    start = time.perf_counter()
    try:
        got = [s.minEatingSpeed(list(piles), h) for h in hs]
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>30s) — prawdopodobnie liniowe szukanie prędkości")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            k = next(k for k, (g, e) in enumerate(zip(got, expected)) if g != e)
            print(f"test_{t}: FAIL  zły wynik dla h={hs[k]}: got={got[k]!r} expected={expected[k]!r}")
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
