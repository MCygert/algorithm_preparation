"""
LC 925 — Long Pressed Name — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: ("ab", "bab") — pierwszy znak typed jest błędny, a równy ostatniemu;
  `typed[j - 1]` przy j = 0 czyta typed[-1] i uznaje go za przytrzymanie.
- test_2: ("alex", "ale") — typed skończył się przed name; łapie zwrócenie
  True bez sprawdzenia, czy name przeczytane do końca.
- test_3: ("alex", "aaleexx") — przytrzymana ostatnia litera; łapie odrzucenie
  nadmiarowego ogona typed i odczyt name za końcem.
- test_4: ("alex", "aaleexa") — name skończone, a w typed został inny znak;
  łapie ignorowanie reszty typed po pętli.
- test_5: ("aaa", "aa") — te same litery, za mało powtórzeń; łapie porównanie
  zbiorów / samej kolejności liter.
- test_6: ("aab", "abb") — tyle samo znaków, ale druga litera zamieniona;
  łapie porównanie samych długości / zbiorów.
- test_7: ("ab", "aa") — niedopasowanie, a reszta typed to przytrzymanie
  aż do końca napisu; pętla przeskakująca bez sprawdzenia granicy czyta
  typed[len(typed)] → IndexError.
- test_8 (perf): 2·10^5 grup liter — wycinanie `typed = typed[1:]` albo
  przebudowa napisów w pętli to O(n²). (Większe niż ograniczenia LC.)
"""
import importlib.util
import os
import random
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "long_pressed_name.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution

CASES = [
    (("ab", "bab"), False),
    (("alex", "ale"), False),
    (("alex", "aaleexx"), True),
    (("alex", "aaleexa"), False),
    (("aaa", "aa"), False),
    (("aab", "abb"), False),
    (("ab", "aa"), False),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.isLongPressedName(*args)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    t_idx = len(CASES) + 1
    rng = random.Random(925)
    name_parts, typed_parts = [], []
    previous = ""
    for _ in range(2 * 10**5):
        letter = rng.choice("abcdefghijklmnopqrstuvwxyz".replace(previous, ""))
        name_count = rng.randint(1, 2)
        name_parts.append(letter * name_count)
        typed_parts.append(letter * (name_count + rng.randint(0, 2)))
        previous = letter
    name, typed = "".join(name_parts), "".join(typed_parts)
    start = time.perf_counter()
    try:
        got = s.isLongPressedName(name, typed)
    except Exception as e:
        print(f"test_{t_idx}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got is not True:
            print(f"test_{t_idx}: FAIL  got={got!r}  expected=True")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t_idx}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n²)")
            failed += 1
        else:
            print(f"test_{t_idx}: OK  ({elapsed:.3f}s)")

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
