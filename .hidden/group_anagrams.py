"""
LC 49 — Group Anagrams — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: ["ab", "aab", "abb", "ba"] — te same litery, inne liczności; łapie klucz
  ze zbioru liter (`set(word)`), który wrzuca "ab", "aab", "abb" do jednej grupy.
- test_2: ["ad", "bc", "da"] — równa suma kodów znaków (97+100 == 98+99); łapie
  klucz z sumy `ord`.
- test_3: ["aa", "bb", ""] — XOR liter się znosi (wszystkie dają 0); łapie klucz z XOR.
- test_4: ["aaaaaaaaaaa", "abbbbbbbbbb", "bbbbbbbbbba"] — liczności 11/0 vs 1/10
  sklejone bez separatora dają ten sam napis "110..."; łapie klucz z liczników
  łączonych `"".join(str(c) ...)`.
- test_5: ["a", "a", "", ""] — duplikaty słów i pustego napisu; łapie gubienie
  powtórzeń (np. zbiór słów w grupie).
- test_6: ["abc", "ab", "c", "cba", "ba"] — różne długości z tymi samymi literami;
  "abc" i "ab" + "c" nie są anagramami.
- test_7 (perf): n = 10^4 słów, długość do 100 (ograniczenia LC) — porównywanie
  każdego słowa z każdym (albo z reprezentantem każdej grupy przy wielu grupach)
  to O(n^2 · k).
"""
import random
import signal
import string
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "group_anagrams.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    ((["ab", "aab", "abb", "ba"],), [["ab", "ba"], ["aab"], ["abb"]]),
    ((["ad", "bc", "da"],), [["ad", "da"], ["bc"]]),
    ((["aa", "bb", ""],), [["aa"], ["bb"], [""]]),
    ((["aaaaaaaaaaa", "abbbbbbbbbb", "bbbbbbbbbba"],), [["aaaaaaaaaaa"], ["abbbbbbbbbb", "bbbbbbbbbba"]]),
    ((["a", "a", "", ""],), [["a", "a"], ["", ""]]),
    ((["abc", "ab", "c", "cba", "ba"],), [["abc", "cba"], ["ab", "ba"], ["c"]]),
]


def normalize(groups):
    return sorted(sorted(g) for g in groups)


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
            got = s.groupAnagrams(list(args[0]))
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
        if got is not None and normalize(got) == normalize(expected):
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    # test wydajnościowy
    t = len(CASES) + 1
    random.seed(42)
    n = 10_000
    bases = ["".join(random.choices(string.ascii_lowercase, k=random.randint(1, 100)))
             for _ in range(3_000)]
    strs = []
    for _ in range(n):
        letters = list(random.choice(bases))
        random.shuffle(letters)
        strs.append("".join(letters))
    reference = {}
    for word in strs:
        reference.setdefault("".join(sorted(word)), []).append(word)
    expected = normalize(reference.values())

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.groupAnagrams(list(strs))
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n^2 · k)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got is None or normalize(got) != expected:
            print(f"test_{t}: FAIL  zły wynik")
            failed += 1
        elif elapsed > 2.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(n^2 · k)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
