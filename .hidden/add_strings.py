"""
LC 415 — Add Strings — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel zadania (sekcja 7): `> 0` vs `>= 0` / indeks 0, ujemny indeks (num[-1]
czyta ostatnią cyfrę zamiast „brak cyfry"), łatanie objawu przypadkiem
specjalnym, warunek pętli z `and` zamiast `or`.

Cel każdego przypadku:
- test_1: "1" + "9" — przeniesienie na samym końcu; łapie pętlę, która
  kończy się z niewypisanym carry (albo łatkę dopisaną tylko dla tego przypadku).
- test_2: "999" + "1" — łańcuch przeniesień i różne długości; łapie
  `and` w warunku pętli (koniec po krótszej liczbie) i odczyt num2[-1].
- test_3: "1" + "999" — to samo z zamienioną kolejnością; łapie rozwiązania,
  które zakładają, że num1 jest dłuższa.
- test_4: "9133" + "0" — druga liczba jednocyfrowa bez przeniesień; łapie
  ciche ponowne dodawanie ostatniej cyfry przez ujemny indeks.
- test_5: "6994" + "36" — przeniesienia w środku, cyfra pod indeksem 0
  dłuższej liczby; łapie `> 0` (pominięta najstarsza cyfra).
- test_6 (perf): dwie liczby po 6·10^5 cyfr — doklejanie cyfry NA POCZĄTEK
  napisu (`result = d + result`) w pętli to O(n^2). (Celowo powyżej limitu
  LC 10^4 — przy mniejszym n różnica jest niewidoczna lokalnie; liniowe ~0.15s, doklejanie na początek ~2.4s.)
- test_7 (reguła z treści): kod nie może używać int(num1) / int(num2)
  na całych napisach.
"""
import random
import re
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "add_strings.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (("1", "9"), "10"),
    (("999", "1"), "1000"),
    (("1", "999"), "1000"),
    (("9133", "0"), "9133"),
    (("6994", "36"), "7030"),
]


def reference(a, b):
    i, j, carry, out = len(a) - 1, len(b) - 1, 0, []
    while i >= 0 or j >= 0 or carry:
        total = carry
        if i >= 0:
            total += ord(a[i]) - 48
            i -= 1
        if j >= 0:
            total += ord(b[j]) - 48
            j -= 1
        out.append(chr(48 + total % 10))
        carry = total // 10
    return "".join(reversed(out))


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.addStrings(*args)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    # test wydajnościowy
    t = len(CASES) + 1
    random.seed(42)
    n = 600_000
    a = str(random.randint(1, 9)) + "".join(random.choice("0123456789") for _ in range(n - 1))
    b = str(random.randint(1, 9)) + "".join(random.choice("0123456789") for _ in range(n - 1))
    expected = reference(a, b)
    start = time.perf_counter()
    try:
        got = s.addStrings(a, b)
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            bad = next((k for k, (x, y) in enumerate(zip(got, expected)) if x != y), None)
            print(f"test_{t}: FAIL  len={len(got)} (expected {len(expected)}), pierwsza różnica na indeksie {bad}")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n^2)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")

    # reguła z treści
    t += 1
    with open(_target, encoding="utf-8") as f:
        # tylko kod klasy — docstring na górze pliku sam zawiera tekst „int(num1)”
        source = f.read().split("class Solution", 1)[-1].split("CASES = [")[0]
    if re.search(r"\bint\(\s*num[12]\s*\)", source):
        print(f"test_{t}: FAIL  int(num1)/int(num2) na całym napisie — zakazane w treści")
        failed += 1
    else:
        print(f"test_{t}: OK")

    total = len(CASES) + 2
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
