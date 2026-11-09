# postep.md — system nauki algorytmów

> **Instrukcja dla AI:** Ten plik jest jedynym źródłem prawdy o moim postępie.
> Na początku każdej sesji przeczytaj go w całości, wykonaj ALGORYTM WYBORU ZADANIA
> (sekcja 3) i przydziel mi **jedno** zadanie. Nie podawaj rozwiązania, podejścia
> ani struktury danych, dopóki o to nie poproszę. Na końcu sesji zwróć
> zaktualizowaną wersję całego pliku.

---

## 1. Profil

| Pole | Wartość |
| --- | --- |
| Cel | Google / Dropbox / Uber — SWE, backend (Python) |
| Poziom startowy | podstawy programowania tak, algorytmy od zera |
| Czas | 5–10 h/tydzień |
| Horyzont | 6+ miesięcy |
| Język rozwiązań | Python |
| Język rozmowy technicznej | angielski (mock interviews po angielsku) |
| Data startu | 2026-09-11 |

---

## 2. Zasady sesji (pętla)

Jedna sesja = ok. 90 minut.

1. **Wybór** — AI wybiera zadanie wg sekcji 3. Podaje tylko: nazwę, link, poziom, **szkielet kodu wg sekcji 3b**. Nic więcej.
2. **Samotna walka** — timer 30 min (easy: 20 min). Bez AI, bez Google, bez czytania hintów na LeetCode.
   - **Zasada 15 minut:** jeśli przez 15 min stoję w jednym miejscu (brak pomysłu albo ten sam błąd bez postępu) → proszę o hint 1, nie czekam do końca timera. Hint 1–2 nie wpływa na licznik „bez hinta 3–4”, więc nic nie kosztuje, a utknięcie dłużej rzadko czegoś uczy.
3. **Hint ladder** — jeśli utknąłem, proszę o podpowiedź po kolei:
   - *poziom 1* — jakie pytanie powinienem sobie zadać
   - *poziom 2* — jaka struktura danych / jaka klasa podejścia
   - *poziom 3* — zarys algorytmu słowami, bez kodu
   - *poziom 4* — pełne rozwiązanie (liczy się jako porażka, zadanie wraca do powtórek)
4. **Kod** — piszę i odpalam na LeetCode. AI nie ocenia poprawności zamiast judge'a.
5. **Review** — wklejam kod. AI sprawdza: złożoność czasowa i pamięciowa, edge case'y, czytelność (czy przeszłoby w Google), czy istnieje istotnie lepsze podejście.
6. **Recall** — jeśli był poziom 4: zamykam wszystko i piszę rozwiązanie od zera z pamięci.
7. **Zapis** — uzupełniam sekcje 5, 6 i 7.

**Zasada twarda:** dzień, w którym przeczytałem rozwiązanie i nie napisałem go sam od zera, nie liczy się jako nauka.

---

## 3. ALGORYTM WYBORU ZADANIA (dla AI)

Wykonaj po kolei, zatrzymaj się na pierwszym trafieniu:

1. **Powtórka-rozgrzewka.** Sprawdź sekcję 6. Jeśli jakieś zadanie ma `Następna powtórka` ≤ dzisiaj → przydziel najstarsze jako rozgrzewkę (maks. 15 min). **Maks. 1 powtórka na sesję**, reszta czeka. Po powtórce **zawsze** przejdź do kroków 2–5 i przydziel nowe zadanie — powtórki nigdy nie blokują nowego materiału.
   - Powtórka nr 1 = to samo zadanie.
   - Powtórka nr 2 i 3 = **inne, nowe zadanie z tego samego wzorca** (nie to samo — zapamiętane rozwiązanie nie sprawdza umiejętności). Wpis w sekcji 6 ma postać „Nowe zadanie (powtórka nr N dla LC X)”.
   - **Szybka ścieżka:** powtórka nr 1 OK bez hinta i w czasie ≤ połowy limitu (medium 15 min, easy 10 min) → zadanie wypada z rotacji.
2. **Słaby punkt?** Jeśli w sekcji 7 błąd o statusie `aktywny` pojawił się ≥ 3 razy → przydziel zadanie celowane w ten błąd, **wybrane z bieżącego wzorca** (`w trakcie`) — słabe punkty ćwiczę przy nowym materiale, a nie zamiast niego. Zadanie celowane liczy się do licznika wzorca. Wpisy `przepracowany`, `styl` i `komunikacja` się nie liczą. Wyjątek: pierwsze zadanie nowego wzorca to zawsze zadanie pokazowe — krok 2 go nie wyprzedza.
3. **Bieżący wzorzec niedomknięty?** Znajdź w sekcji 5 pierwszy wzorzec ze statusem `w trakcie`. Jeśli ma < 5 rozwiązanych zadań **lub < 4 bez hinta poziomu 3–4** → przydziel kolejne z tego wzorca, stopniowo trudniejsze.
4. **Domknięcie wzorca.** Jeśli wzorzec ma ≥ 5 rozwiązanych i ≥ 4 z nich bez hinta poziomu 3–4 → oznacz `opanowany`, ustaw następny wzorzec na `w trakcie` i przydziel jego zadanie pokazowe (easy).
   - **Teoria przed nową strukturą danych.** Jeśli nowy wzorzec wprowadza strukturę albo technikę, której jeszcze nie używałem (linked list, drzewo binarne, graf, heap, trie, rekurencja) → przed zadaniem pokazowym AI daje 20–30 min teorii o **samej strukturze**: czym jest, jak ją zapisać w Pythonie (klasa węzła, lista sąsiedztwa, `heapq` itd.), podstawowe operacje i ich złożoność, plus 2–3 krótkie ćwiczenia mechaniczne (np. zbuduj listę z tablicy, wypisz węzły). Bez algorytmów wzorca — te poznaję w zadaniu pokazowym.
5. **Nic nie pasuje** → zadanie mixed z losowego `opanowanego` wzorca, ale bez podawania mi, z którego.

**Dodatkowe reguły:**

- **Sesja idiomów Pythona (jednorazowa).** Ok. 60 min ćwiczeń na narzędzia, nie na zadania: `dict.get` / `setdefault`, `defaultdict`, `Counter`, `deque`, `heapq`, `sorted(key=...)`, `enumerate`, `zip`, generatory w `sum()` / `max()`. AI przygotowuje plik w `code/` z krótkimi ćwiczeniami i testami. Robię ją, kiedy poproszę, najpóźniej przed zadaniem pokazowym wzorca 4. Nie liczy się do licznika sesji (mock co 4. sesja) ani do żadnego wzorca. Plik: `code/python_idioms.py` (14 ćwiczeń, 25 testów). Status: **zrobiona 2026-10-31** (25/25; pytania o `defaultdict` vs `setdefault`, `Counter`, `heapify` zwracające `None`, `heapify_max` vs minus, `sorted(key=...)`, `zip(*matrix)`). Mock interview i zadanie celowane przechodzą na następną sesję.
- **Wyjątek przy domknięciu sliding window (decyzja 2026-11-02).** Licznik 5/5 spełnia krok 4, ale wszystkie pięć zadań miało okno stałej długości, więc wzorzec zostaje `w trakcie`, dopóki nie rozwiążę 2 zadań z oknem o zmiennej długości bez hinta poziomu 3–4. Kolejne zadania tego wzorca (także celowane) wybieraj spośród takich zadań, ale nie mów mi, że okno ma zmienną długość.
- **Sesje samych powtórek po sliding window (decyzja 2026-11-05).** Po najbliższym mock interview, zamiast kroków 1–5, kolejne sesje to tylko powtórki nr 1 w tej kolejności: LC 1493 (od zera, bez własnego kodu z 2026-11-03), LC 209, LC 3, LC 1208, LC 1695. Limit 1 powtórki na sesję i 15 min rozgrzewki tu nie obowiązują; limit czasu jak dla zwykłego zadania, szybka ścieżka bez zmian. Powtórka z hintem 3–4 wraca na koniec tej listy. Wyjątek kończy się, gdy wszystkie pięć przejdzie powtórkę bez hinta 3–4; wtedy sliding window zostaje oznaczony jako `opanowany` (wyjątek o oknie zmiennej długości spełniony 2026-11-06: LC 1695 i mock LC 904; decyzja 2026-11-06, żeby domknąć wzorzec dopiero po tej serii) i wraca normalny algorytm, zaczynając od zaległych powtórek (m.in. LC 11, LC 202, LC 680). Powtórki nie liczą się do licznika wzorca ani do 2 zadań z tamtego wyjątku.
- Nigdy nie mów mi, jakiego wzorca dotyczy nowe zadanie (poza zadaniem pokazowym otwierającym wzorzec). Rozpoznanie wzorca to połowa rozmowy rekrutacyjnej.
- Co 4. sesja → zamiast normalnego zadania: **mock interview** (sekcja 4).
- Jeśli ostatnie 3 zadania skończyły się hintem poziomu 4 → cofnij poziom trudności i daj coś z już opanowanego wzorca. Frustracja > brak postępu.
- **Zamykanie słabych punktów.** Po zadaniu celowanym każdy błąd, w który celowało, a którego nie popełniłem, dostaje status `przepracowany (data)`. Jeśli przepracowany błąd wróci w dowolnym zadaniu → status wraca na `aktywny`, licznik rośnie dalej od poprzedniej wartości.
- **Styl (nazewnictwo, formatowanie wg PEP 8).** Takie wpisy mają status `styl` i nie uruchamiają kroku 2. W zwykłych sesjach AI wspomina o nich w review jednym zdaniem, ale nie podbija licznika — często skracam nazwy celowo, żeby było szybciej. Licznik rośnie tylko na mock interview (sekcja 4), bo tam piszę tak jak na prawdziwej rozmowie.
- **Aktywne są tylko błędy, które psują wynik** — zły indeks, pętla nieskończona, zły wynik, zła złożoność. Tylko one mogą uruchomić krok 2.
- **Komunikacja (uzasadnienie poprawności, opis podejścia na głos).** Takie wpisy mają status `komunikacja` i nie uruchamiają kroku 2. W zwykłych sesjach AI może dopytać i w review dać pełny argument jednym akapitem, ale nie podbija licznika. Licznik rośnie tylko na mock interview, gdzie komunikacja jest oceniana osobno (sekcja 8).

---

## 3b. SZKIELET KODU (dla AI)

Razem z zadaniem zwróć jeden plik `.py` gotowy do odpalenia lokalnie przez `python zadanie.py`.

**Twarde zasady — złamanie którejkolwiek psuje sens ćwiczenia:**

- Sygnatura funkcji dokładnie taka jak na LeetCode, ciało = `pass` i komentarz `# TODO`. Zero kodu naprowadzającego, zero zaczętych zmiennych, zero importów, których rozwiązanie nie wymaga (`heapq`, `Counter`, `deque` w imporcie to gotowa podpowiedź — nie dawaj).
- **Testy widoczne = tylko przykłady z treści zadania + 2–3 mechaniczne przypadki brzegowe** (pusty input, jeden element, wszystkie elementy równe). Nic, co ujawnia trik.
- Nazwy testów neutralne: `test_1`, `test_2`. Nigdy `test_handles_overlapping_intervals`.
- Bez zewnętrznych zależności — czysty Python, gołe `assert`, własna pętla po przypadkach. Nie pytest.
- Runner ma przejść **wszystkie** przypadki i wypisać podsumowanie, a nie wywalić się na pierwszym błędzie.
- Dopisz `# --- HIDDEN ---` na końcu jako pusty placeholder.

**Testy ukryte** — przygotuj je, ale **pokaż dopiero gdy napiszę „skończone"**. To 4–6 przypadków celujących w to, co faktycznie wywala naiwne rozwiązania, plus jeden test wydajnościowy na dużym losowym wejściu (odpowiednik TLE na LeetCode). Wcześniej ich nie ujawniaj nawet w skrócie.

**Format:**

```python
"""
LC 121 — Best Time to Buy and Sell Stock  [Easy]
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
"""
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # TODO
        pass


CASES = [
    # (args, expected)
    (([7, 1, 5, 3, 6, 4],), 5),
    (([7, 6, 4, 3, 1],), 0),
    (([],), 0),
    (([5],), 0),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.maxProfit(*args)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
```

Dla zadań, gdzie kolejność wyniku nie ma znaczenia lub odpowiedzi jest wiele, zamiast `==` daj w komentarzu jasno, jak porównywać — i nie ukrywaj tego, bo to część specyfikacji, nie podpowiedź.

---

## 4. Mock interview (co 4. sesja)

Prompt do wklejenia:

> Jesteś interviewerem w Google. Daj mi jedno zadanie medium — nie mów, jakiego jest typu.
> Ja myślę na głos po angielsku. Nie podpowiadaj, dopóki nie utknę na 5 minut.
> Wymagaj, żebym opisał podejście i złożoność ZANIM napiszę kod.
> Na koniec oceń mnie osobno: problem solving / coding / communication — skala 1–4, z uzasadnieniem.

Wynik zapisuję w sekcji 8.

---

## 5. Wzorce — mapa postępu

Statusy: `nieruszony` / `w trakcie` / `opanowany`

| # | Wzorzec | Status | Rozwiązanych | Bez hinta 3–4 |
| --- | --- | --- | --- | --- |
| 1 | Tablice + two pointers | opanowany | 16 | 9 |
| 2 | Hashmapa / zbiory | opanowany | 5 | 4 |
| 3 | Sliding window | w trakcie | 10 | 7 |
| 4 | Stack | nieruszony | 0 | 0 |
| 5 | Binary search | nieruszony | 0 | 0 |
| 6 | Linked list | nieruszony | 0 | 0 |
| 7 | Drzewa binarne — DFS | nieruszony | 0 | 0 |
| 8 | Drzewa binarne — BFS | nieruszony | 0 | 0 |
| 9 | Grafy — BFS/DFS | nieruszony | 0 | 0 |
| 10 | Backtracking | nieruszony | 0 | 0 |
| 11 | Heap / top-K | nieruszony | 0 | 0 |
| 12 | Intervals | nieruszony | 0 | 0 |
| 13 | Prefix sum | nieruszony | 0 | 0 |
| 14 | Topological sort | nieruszony | 0 | 0 |
| 15 | Trie | nieruszony | 0 | 0 |
| 16 | DP 1D | nieruszony | 0 | 0 |
| 17 | DP 2D | nieruszony | 0 | 0 |

---

## 6. Log zadań i powtórek

Interwały powtórek: **+1 dzień → +7 dni → +30 dni**. Po trzeciej udanej powtórce zadanie wypada z rotacji.
Jeśli powtórka się nie uda → interwał wraca do +1 dnia.
Powtórka nr 2 i 3 to inne zadanie z tego samego wzorca; szybka ścieżka i limit 1 powtórki na sesję — sekcja 3, krok 1.

| Data | Zadanie | Wzorzec | Max hint | Czas | Wynik | Powtórka nr | Następna powtórka |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-09-18 | LC 125 Valid Palindrome | tablice + two pointers | brak | 10 min | OK (slicing, O(n) pamięci) | 0 | 2026-09-19 |
| 2026-09-18 | LC 125 Valid Palindrome — wersja O(1) pamięci | tablice + two pointers | 2 | — | OK | 0 | 2026-09-19 |
| 2026-09-21 | LC 125 Valid Palindrome — powtórka (O(1) pamięci) | tablice + two pointers | brak | 20 min | OK | 1 | 2026-09-28 |
| 2026-09-22 | LC 11 Container With Most Water | tablice + two pointers | 3 | 50 min | OK (Accepted, 47ms/92%, 29.45MB/88.54%) | 0 | 2026-09-23 |
| 2026-09-23 | LC 11 Container With Most Water — powtórka | tablice + two pointers | brak | — | OK (po własnej poprawce błędu priorytetu operatorów) | 1 | 2026-09-30 |
| 2026-10-05 | LC 125 Valid Palindrome — powtórka (O(1) pamięci) | tablice + two pointers | brak | — | OK | 2 | 2026-11-04 |
| 2026-10-05 | LC 11 Container With Most Water — powtórka | tablice + two pointers | brak | — | OK | 2 | 2026-11-04 |
| 2026-10-06 | LC 15 3Sum | tablice + two pointers | 3 | ~40 min (70 z przerwami) | OK (Accepted, 655ms/39.03%, 22.18MB/83.13%) | 0 | 2026-10-07 |
| 2026-10-07 | LC 15 3Sum — powtórka | tablice + two pointers | 3 | 35 min | NIEUDANA — działa (5/5, 6/6 ukryte, perf 0.31s), ale potrzebny hint 3 (pętla nieskończona przez `not` w warunku) | 1 | 2026-10-08 |
| 2026-10-08 | LC 15 3Sum — powtórka | tablice + two pointers | brak | 15–20 min | OK (po własnej poprawce `left = i` → `i + 1` po teście ukrytym; 6/6 ukryte, perf 0.31s) | 1 | 2026-10-15 |
| 2026-10-08 | LC 75 Sort Colors (celowane: nazewnictwo) | tablice + two pointers | 3 | 30 min | OK (5/5, 7/7 ukryte, perf n=10^6: 0.07s); nazewnictwo NIEZALICZONE — kolory w nazwach zamienione, `iterator` | 0 | 2026-10-09 |
| 2026-10-11 | LC 75 Sort Colors — powtórka | tablice + two pointers | 1 | 20 min | OK (5/5, 7/7 ukryte, perf n=10^6: 0.04s); warunek `< x + 1` zamiast `<=`, `iterator` dalej w nazwie | 1 | 2026-10-18 |
| 2026-10-11 | LC 80 Remove Duplicates from Sorted Array II (celowane: nazewnictwo) | tablice + two pointers | 3 | 40 min | OK (4/4, 7/7 ukryte, perf n=3·10^5: 0.013s); nazewnictwo OK (`write_position`, `i`); start od przesuwania elementów w lewo, warunek z `nums[left - 1]` (dopuszcza 1 kopię zamiast 2) | 0 | 2026-10-12 |
| 2026-10-12 | LC 80 Remove Duplicates from Sorted Array II — powtórka | tablice + two pointers | brak | 10 min (kod ~5 min) | OK (4/4, 7/7 ukryte, perf n=3·10^5: 0.015s); nadpisanie zamiast swapu, warunek `nums[writing_position - 2]` poprawny, `i < 2` chroni przed ujemnym indeksem | 1 | 2026-10-19 |
| 2026-10-13 | LC 88 Merge Sorted Array (celowane: nazewnictwo) | tablice + two pointers | 4 | — | NIEUDANA — po hincie 2 ukryte 4/7 (`nums1[-1]`/`nums2[-1]` po wyczerpaniu tablicy, `while > 0` pomija indeks 0, remis nieobsłużony w if/elif, łatka `if m == 0`); przy poprawce zanegowany warunek z `and` zamiast `or` → hint 4; recall od zera OK (4/4, 7/7, perf 0.016s); nazewnictwo częściowo NIEZALICZONE (`end_of_first_array`, `already_sorted`) | 0 | 2026-10-14 |
| 2026-10-14 | LC 88 Merge Sorted Array — powtórka | tablice + two pointers | brak | 15 min | OK po własnej poprawce `reader_1 > 0` → `>= 0` po teście ukrytym (4/4, 7/7 ukryte, perf 0.015s); pętla po `nums2`, remis w jednej gałęzi, bez łatki `m == 0`; nazewnictwo OK (`reader_1`, `reader_2`, `writer`) | 1 | 2026-10-21 |
| 2026-10-14 | LC 844 Backspace String Compare (celowane: ujemny indeks) | tablice + two pointers | 4 | 15 min (1. podejście) | NIEUDANA — źle zrozumiana treść (`#` jako podział, porównanie tylko części po ostatnim `#`), kopiuj-wklej `s` zamiast `t`; ukryte 1/6. Własna poprawka bez hinta: wersja z usuwaniem znaków, O(n²) (9/9 ukryte po rozszerzeniu testów). Wersja na indeksach O(1) pamięci: hint 2 → hint 4. Ujemny indeks tym razem pilnowany (`>= 0`). Recall przeniesiony na powtórkę | 0 | 2026-10-15 |
| 2026-10-15 | LC 15 3Sum — powtórka | tablice + two pointers | brak | 15 min | OK (5/5, 6/6 ukryte, perf 0.31s); wszystkie dawne pułapki pod kontrolą; uwagi: `summary_of_three_numbers` (summary ≠ suma), wrócił zbędny `if len(nums) < 2`, w `while` odczyt elementu przed sprawdzeniem granic | 2 | 2026-11-14 |
| 2026-10-15 | LC 844 Backspace String Compare — powtórka (recall wersji na indeksach) | tablice + two pointers | 3 | ~30 min | NIEUDANA — działa (8/8, 9/9 ukryte, perf 0.02s), ale: `while read_s > 0` w pętlach wewnętrznych pomija indeks 0 (hint 1), pętla zewnętrzna z `and` zamiast `or`, brak obsługi „skończył się tylko jeden napis” → odczyt `s[-1]` (hint 3); większość czasu na tym ostatnim warunku; nazewnictwo OK (`read_s`, `skip_s`) | 1 | 2026-10-16 |
| 2026-10-15 | LC 167 Two Sum II (mock interview) | tablice + two pointers | brak | — | OK (4/4, 6/6 ukryte, perf n=10^5: 0.004s); słownik → dwa wskaźniki z poprawną złożonością obu; kod czysty od pierwszego uruchomienia | 0 | 2026-10-16 |
| 2026-10-16 | LC 844 Backspace String Compare — powtórka (2. próba) | tablice + two pointers | brak | 8 min | OK (8/8, 9/9 ukryte, perf 0.019s); wersja na indeksach O(1): `>= 0` w pętlach wewnętrznych, `or` w zewnętrznej, jedno sprawdzenie „skończył się któryś → równe tylko, jeśli oba”; pozostała duplikacja pętli wewnętrznych | 1 | 2026-10-23 |
| 2026-10-16 | LC 167 Two Sum II — powtórka | tablice + two pointers | brak | 5 min | OK (4/4, 6/6 ukryte, perf 0.003s); uzasadnienie poprawności nadal niepełne (najpierw „nie wyjdzie poza zakres”, potem „przesunięcie zmniejsza sumę” — bez „najmniejszy kandydat już za duży”) | 1 | 2026-10-23 |
| 2026-10-16 | LC 283 Move Zeroes (celowane: O(n²) przez usuwanie w środku listy) | tablice + two pointers | 1 | 5 min + 10 min poprawki | OK po własnej poprawce po teście ukrytym (5/5, 7/7 ukryte, perf n=2·10^5: 0.008s); cel zaliczony — nadpisywanie O(n)/O(1), bez remove/insert; 1. podejście 3/7: zbędne `i > 0` pomijało indeks 0, przy `write == read` zapis liczby i od razu `0` w tę samą komórkę; `sorted_numbers` jako nazwa pozycji zapisu | 0 | 2026-10-17 |
| 2026-10-16 | LC 977 Squares of a Sorted Array (celowane: `> 0` vs `>= 0`, indeks 0) | tablice + two pointers | 3 | — | NIEDOKOŃCZONE — wersja z sortowaniem O(n log n) działa (4/4 widoczne; ukryte nieuruchomione); złożoność podana jako O(n · n log n) zamiast O(n + n log n) = O(n log n). Wersja O(n) zaprojektowana samodzielnie (punkt podziału ujemne/nieujemne + dwa wskaźniki na zewnątrz + zapis do nowej listy), ale obsługę brzegów (prawy = len(nums) / lewy = -1 jako pusta strona zamiast przypadku specjalnego „wszystkie ujemne”) podałem → hint 3; kodu O(n) brak — do napisania przy powtórce | 0 | 2026-10-17 |
| 2026-10-19 | LC 283 Move Zeroes — powtórka | tablice + two pointers | brak | 2 min | OK (5/5, 7/7 ukryte, perf n=2·10^5: 0.008s); swap zamiast dwóch przypisań — przypadek `write == i` obsłużony; bez zbędnego `i > 0`, bez remove/insert; nazewnictwo OK (`write`, `i`) | 1 | wypada z rotacji (szybka ścieżka, 2026-10-28) |
| 2026-10-19 | LC 977 Squares of a Sorted Array — powtórka (wersja O(n)) | tablice + two pointers | brak | 22 min (~8 min na szukanie literówki `append[]`) | OK (4/4, 6/6 ukryte, perf n=2·10^5: 0.07s); punkt podziału + dwa wskaźniki na zewnątrz, brzegi bez przypadku specjalnego (`right = len(nums)` / `left = -1` jako pusta strona), `>= 0`, `or` w pętli zewnętrznej, remis w `else`; uwagi: `lowest_number` dla najmniejszej wartości bezwzględnej, `<= len(nums) - 1` zamiast `< len(nums)`, zbędne warunki w gałęziach; prostsza wersja (wskaźniki od końców do środka, zapis od końca wyniku) omówiona w review | 1 | 2026-10-26 |
| 2026-10-19 | LC 75 Sort Colors — powtórka | tablice + two pointers | brak | 20 min (z poprawką) | OK po własnej poprawce po teście ukrytym (6/6, 7/7 ukryte, perf n=10^6: 0.067s); 1. podejście 4/7 — bieżący wskaźnik przesuwany także po zamianie z prawym końcem (nieobejrzany element pominięty); konwencja granic spójna (`right` = ostatni nieobejrzany, `<=`); nazewnictwo częściowo NIEZALICZONE (`comparator` dla indeksu odczytu, `left`/`right` bez znaczenia) | 1 | 2026-10-26 |
| 2026-10-19 | LC 80 Remove Duplicates from Sorted Array II — powtórka | tablice + two pointers | brak | 15 min | OK (4/4, 7/7 ukryte, perf n=3·10^5: 0.014s); porównanie z `nums[write - 2]` (już zapisany wynik), ochrona `write < 2` zamiast `i < 2`; nazewnictwo OK (`write`, `i`); drobiazg: `write +=1` (PEP 8) | 2 | 2026-11-18 |
| 2026-10-20 | LC 881 Boats to Save People (mock interview) | tablice + two pointers | brak | — | OK (5/5, 6/6 ukryte, perf n=5·10^4: 0.006s); sort + dwa wskaźniki od końców od razu, kod poprawny przy pierwszym uruchomieniu, `while left <= right` bez przypadku specjalnego dla środkowej osoby (po dopytaniu); uzasadnienie „za ciężki → płynie sam” poprawne, uzasadnienia „pasuje → paruj z najlżejszym” brak mimo trzech pytań, chwilowe porzucenie poprawnego podejścia po pytaniu o uzasadnienie | 0 | 2026-10-21 |
| 2026-10-21 | LC 88 Merge Sorted Array — powtórka | tablice + two pointers | brak | 20 min (z poprawkami) | OK po własnej poprawce po teście ukrytym (5/5, 7/7 ukryte, perf 0.016s); 1. podejście 5/7 — `nums1_reader > 0` (indeks 0 pominięty); po zmianie na `>= 0` odczyt `nums2[nums2_reader]` przy wyczerpanym `nums2` → `IndexError` na pustym `nums2`, załatany `if nums2_reader < 0: return`; po pytaniu o przyczynę łatki samodzielna przeróbka: `nums2_reader < 0 or ...` w warunku, ale martwy `elif nums2_reader < 0` i `a or b and c` bez nawiasów; pętla `while writer >= 0` zamiast `while nums2_reader >= 0` (wersja z 2026-10-14 nie odtworzona); nazewnictwo OK | 2 | 2026-11-20 |
| 2026-10-21 | LC 881 Boats to Save People — powtórka | tablice + two pointers | brak | 2 min | OK (5/5, 6/6 ukryte, perf n=5·10^4: 0.006s); kod jak na mocku, duplikacja `number_of_boats += 1` / `right -= 1` w obu gałęziach nadal nie usunięta; uzasadnienie poprawności (o które prosiłem) nie podane — świadoma decyzja | 1 | wypada z rotacji (szybka ścieżka, 2026-10-28) |
| 2026-10-21 | LC 415 Add Strings (celowane: `> 0`/indeks 0, ujemny indeks, łatanie objawu, `and`/`or` w warunku pętli) | tablice + two pointers | 1 | 18 min (obie próby) | OK po własnej poprawce (6/6, 7/7 ukryte, perf 6·10^5 cyfr: 0.16s); 1. próba obeszła zakaz z treści — ręczna zamiana całego napisu na int (`transform_to_int`, `sum` zasłania builtin), perf 87s (O(n²) na dużych intach); 2. próba: `>= 0`, `or`, odczyt chroniony przed ujemnym indeksem, ale carry gubione po wyjściu z pętli (ukryte 4/7); po naprowadzeniu „co się dzieje po wyjściu z pętli” (hint 1) poprawka w warunku pętli (`or carry`), bez łatki za pętlą; uwagi: `first_number`/`second_number` dla cyfr, brak spacji wokół operatorów | 0 | 2026-10-22 |
| 2026-10-26 | LC 415 Add Strings — powtórka | tablice + two pointers | brak | 12 min | OK (5/5, 7/7 ukryte, perf 6·10^5 cyfr: 0.19s); recall wersji z 2026-10-21 bez błędów od pierwszego uruchomienia: `>= 0`, `or` + `cover` w warunku pętli, odczyt chroniony przed ujemnym indeksem, bez łatki za pętlą; uwagi: `cover` zamiast `carry`, `total%10` bez spacji; widoczny test_1 zakomentowany | 1 | 2026-11-02 |
| 2026-10-26 | LC 844 Backspace String Compare — powtórka | tablice + two pointers | brak | 19 min | OK (8/8, 9/9 ukryte, perf 0.021s); wersja na indeksach O(1) poprawna od pierwszego uruchomienia: `>= 0` w pętlach wewnętrznych, `or` w zewnętrznej, sprawdzenie „skończył się któryś → równe tylko, jeśli oba” przed odczytem; nazewnictwo OK (`s_reader`, `s_skip`); duplikacja pętli wewnętrznych nadal (bez błędu kopiuj-wklej) — funkcja pomocnicza omówiona w review | 2 | 2026-11-25 |
| 2026-10-27 | LC 167 Two Sum II — powtórka | tablice + two pointers | brak | 1 min | OK (4/4, 6/6 ukryte, perf n=10^5: 0.003s); dwa wskaźniki od pierwszego uruchomienia, trafienie w pierwszej gałęzi, spacje wokół `+` poprawione; uzasadnienie poprawności nadal niepełne („na lewo od right są mniejsze, szukamy mniejszej do pary z najmniejszą” — kierunek ruchu, bez „najmniejszy kandydat już za duży → right nie ma pary”) | 2 | 2026-11-26 |
| 2026-10-27 | LC 75 Sort Colors — powtórka | tablice + two pointers | brak | 3 min (1 min + 2 min poprawki) | OK po własnej poprawce (6/6, 7/7 ukryte, perf n=10^6: 0.07s); 1. wersja powtórzyła błąd z 2026-10-19 (bieżący wskaźnik przesuwany po zamianie z prawym końcem), poprawiona samodzielnie; po poprawce `reader` stoi po zamianie z prawej, idzie po zamianie z lewej; konwencja granic spójna (`right_colors` = ostatni nieobejrzany, `<=`); styl: `left_colors`/`right_colors` nie mówią, co oznaczają | 2 | 2026-11-26 |
| 2026-10-28 | LC 392 Is Subsequence — nowe zadanie (powtórka nr 2 dla LC 977) | tablice + two pointers | brak | 5 min | OK (6/6, 7/7 ukryte, perf len(t)=10^6: 0.035s) od pierwszego uruchomienia; `return True` w specjalnej gałęzi „dopasowano ostatni znak s” w środku pętli → do tego łatka `if len(s) == 0: return True`; wersja bez łatki (`return s_reader == len(s)` po pętli) podana na prośbę po zaliczeniu; `t_reader += 1` powtórzone w każdej gałęzi | 2 | 2026-11-27 (powtórka nr 3 dla LC 977) |
| 2026-10-28 | LC 1679 Max Number of K-Sum Pairs (mock interview) | tablice + two pointers | brak | 3 min (kod) | OK (4/4, 7/7 ukryte, perf n=10^5: 0.011s); kod poprawny od pierwszego uruchomienia; sort + dwa wskaźniki, O(n log n) / O(n) przez sort; w opisie warunek stopu „gdy left wskaże to samo pole co right” — poprawione na `left < right` po trace `[1, 4]`; argument „za duże → right nie ma pary nawet z najmniejszym” poprawny; argument dla gałęzi „trafienie” niepełny; walkthrough kodu na przykładzie pominięty; wersja O(n) bez sortowania omówiona w review | 0 | 2026-10-29 |
| 2026-10-28 | LC 242 Valid Anagram (zadanie pokazowe) | hashmapa / zbiory | brak | 15 min (część na przypomnienie API słownika) | OK (4/4, 7/7 ukryte, perf n=5·10^5: 0.057s) od pierwszego uruchomienia; zliczanie w słowniku: +1 dla `s`, −1 dla `t`, na końcu wszystkie wartości == 0; O(n) czasu, O(1) pamięci (26 liter); uwagi: zbędny `if/else` obok `.get(letter, 0)`, `0 == x`, `.items()` z nieużywanym kluczem, nieużywany `from itertools import count`, brak szybkiego wyjścia przy różnych długościach | 0 | 2026-10-29 |
| 2026-10-28 | LC 350 Intersection of Two Arrays II (celowane: usuwanie/wstawianie w środku listy → O(n²)) | hashmapa / zbiory | brak | 18 min | OK (5/5, 7/7 ukryte, perf n=2·10^5: 0.022s) od pierwszego uruchomienia; cel zaliczony — licznik w słowniku zmniejszany w O(1) zamiast `remove` z listy; O(n + m) czasu, O(n) pamięci (słownik z krótszej tablicy → O(min(n, m)) omówione w review); uwagi: `nums` dla pojedynczej liczby, `number_keeper`, `.get(x, 0) - 1` zamiast `-= 1` przy istniejącym kluczu; follow-upy (posortowane → dwa wskaźniki, `nums2` na dysku) omówione | 0 | 2026-10-29 |
| 2026-10-29 | LC 1679 Max Number of K-Sum Pairs — powtórka | tablice + two pointers | brak | 2 min | OK (4/4, 7/7 ukryte, perf n=10^5: 0.011s) od pierwszego uruchomienia; kod jak na mocku: sort + dwa wskaźniki, `while left < right` od razu (bez „left == right” z mocka), przy trafieniu przesunięte oba wskaźniki; O(n log n) / O(n) przez sort; drobiazg: `sort()` modyfikuje wejście | 1 | wypada z rotacji (szybka ścieżka, 2026-10-29) |
| 2026-10-29 | LC 202 Happy Number (celowane: warunek stopu → pętla nieskończona) | hashmapa / zbiory | 1 | 35 min (limit 20) | OK (3/3, 7/7 ukryte, perf n ∈ [1, 2·10^5]: 1.45s); cel NIEZALICZONY — 1. wersja: `while cache.get(n, 0) == 0`, gdzie `n` nigdy się nie zmienia (aktualizowany był `first_number`), a do tego oczekiwanie, że wróci liczba startowa (2), choć cykl jej nie zawiera → pętla nieskończona; po hincie 1 poprawka sama; wersja końcowa: słownik z licznikiem odwiedzin, wpis po obliczeniu następnika, sprawdzenie przed → próg `< 2` (cykl obchodzony drugi raz) zamiast zbioru i sprawdzenia „już widziane” przed dodaniem; uwagi: `cache` (to nie cache), `first_number` dla bieżącej liczby, `multiplied_number`/`sum_digits` dla sumy kwadratów, `nums` dla jednej liczby; wersja O(1) pamięci (wolny/szybki wskaźnik) omówiona w review | 0 | 2026-10-30 |
| 2026-10-29 | LC 242 Valid Anagram — powtórka | hashmapa / zbiory | brak | 5 min | OK (4/4, 7/7 ukryte, perf n=5·10^5: 0.046s) od pierwszego uruchomienia; wszystkie uwagi z 2026-10-28 poprawione: `.get(letter, 0) ± 1` bez `if/else`, `.values()`, szybkie wyjście przy różnych długościach, bez `0 == x` i zbędnego importu; styl: `cache` dla liczników liter (drugi raz dziś) | 1 | wypada z rotacji (szybka ścieżka, 2026-10-29) |
| 2026-10-29 | LC 128 Longest Consecutive Sequence (celowane: warunek stopu → pętla nieskończona; przesuwanie bez rozróżnienia, czy element obejrzany) | hashmapa / zbiory | 3 | 50 min (limit 30) | OK (6/6, 7/7 ukryte, perf n=10^5: 0.009s) od pierwszego uruchomienia; najpierw pomysł z sortowaniem O(n log n) (sam), po hincie 1–2–3 wersja O(n): zbiór, start tylko od początków ciągów (`number - 1` nie w zbiorze), `while current + 1 in set` z poprawnie zmienianą zmienną; cele bez błędu, ale po hincie 3, którego zarys obejmował oba miejsca; uwagi: zbędna lista `lowest_numbers` (drugie przejście, dodatkowa pamięć), `if/continue/else` zamiast `if not in`, `temporary_lowest` dla bieżącej liczby, `temporary_sequence` dla długości; pytanie o API: sprawdzenie przynależności `in` zamiast „wyciągania” ze zbioru | 0 | 2026-10-30 |
| 2026-10-30 | LC 350 Intersection of Two Arrays II — powtórka | hashmapa / zbiory | brak | 8 min | OK (5/5, 7/7 ukryte, perf n=2·10^5: 0.029s) od pierwszego uruchomienia; kod znak w znak jak 2026-10-28 — licznik w słowniku, O(n + m) / O(n); uwagi stylu z 2026-10-28 niewprowadzone (`nums` dla jednej liczby, `number_keeper`, `.get(x, 0) - 1` zamiast `-= 1`) | 1 | wypada z rotacji (szybka ścieżka, 2026-10-30) |
| 2026-10-30 | LC 49 Group Anagrams | hashmapa / zbiory | brak | 18 min | OK (4/4, 7/7 ukryte, perf n=10^4: 0.026s) od pierwszego uruchomienia; słownik: klucz = posortowane litery sklejone `''.join(sorted(word))`, `setdefault(key, []).append(word)`; O(n · k log k) / O(n · k); dwa pytania o API w trakcie (idiom „lista jako wartość w słowniku”, `TypeError: unhashable type: 'list'` — `sorted()` zwraca listę); uwagi: druga pętla kopiująca grupy zamiast `list(d.values())`, `sorted_word` dla klucza, `values` dla jednej grupy, brak spacji po `=`; klucz z krotki 26 liczników (O(n · k)) omówiony w review | 0 | 2026-10-31 |
| 2026-10-30 | LC 202 Happy Number — powtórka | hashmapa / zbiory | brak | ~10 min (dokładnie nieznane) | OK (3/3, 7/7 ukryte, perf n ∈ [1, 2·10^5]: 2.58s) od pierwszego uruchomienia; pętla kończy się poprawnie, zmienna z warunku zmieniana w ciele (`n` przepinane świadomie — int niemutowalny, pytanie o modyfikację wejścia ma sens dla list); nadal słownik z licznikiem i próg `<= 2` zamiast zbioru i „już widziane” → cykl obchodzony 3×, perf gorszy niż 2026-10-29 (1.45s); uwagi: `n: str` w funkcji pomocniczej, `all_numbers_to_power`, zbędna lista w `sum(...)`; czas na granicy szybkiej ścieżki — zostaje w rotacji na prośbę | 1 | 2026-11-06 (powtórka nr 2 dla LC 202) |
| 2026-10-30 | LC 643 Maximum Average Subarray I (zadanie pokazowe) | sliding window | 2 | 40 min (limit 20) | OK po poprawce po teście ukrytym (5/5, 7/7 ukryte, perf n=10^5, k=5·10^4: 0.007s); najpierw brute force, złożoność oszacowana jako O(n/k) (liczba okien to n − k + 1, łącznie (n − k + 1) · k) — doliczone z pomocą; po hincie 1 (czym różnią się sąsiednie okna) wzór `abs(wypadający − wchodzący) + total` — poprawiony na „− wypadający + wchodzący” po kontrprzykładzie, przed kodem; złożoność O(n) / O(1) podana samodzielnie; 1. wersja 6/7 ukryte (zły wynik w perf): jedna zmienna `biggest_total` jako suma bieżącego okna i maksimum naraz → suma okna gubiona, gdy nowe okno gorsze; próba naprawy przez indeksy (`1 if 0 else k - 1` — zawsze `k - 1`); po hincie 2 (dwie zmienne) poprawka; wersja końcowa po review: jeden indeks `for end in range(k, len(nums))`, `nums[end - k]` jako wypadający, `max()`; pytanie o API: suma pierwszych k bez wycinka (generator); styl: `begginig_of_slice`, `previous_window` dla sumy, `biggest_total/k` bez spacji | 0 | 2026-10-31 |
| 2026-10-30 | LC 128 Longest Consecutive Sequence — powtórka | hashmapa / zbiory | brak | 8 min | OK (6/6, 7/7 ukryte, perf n=10^5: 0.009s) od pierwszego uruchomienia; uwagi z 2026-10-29 wprowadzone: bez listy `lowest_numbers` i drugiego przejścia, `if ... not in` zamiast `if/continue/else`, `max()`; O(n) / O(n); styl: `lowest_number` dla bieżącego końca ciągu, `temp_sequence` dla długości | 1 | wypada z rotacji (szybka ścieżka, 2026-10-30) |
| 2026-10-30 | LC 1456 Maximum Number of Vowels in a Substring of Given Length | sliding window | brak | 17 min | OK po własnych poprawkach po teście ukrytym (6/6, 7/7 ukryte, perf len(s)=10^5, k=5·10^4: 0.008s); 1. wersja 3/7: `range(k - 1, ...)` → w 1. iteracji `s[end - k]` = `s[-1]` (ostatni znak zamiast „nic”) i `s[k - 1]` policzone drugi raz; 2. wersja 6/7: `range(k, len(s) - 1)` pomija ostatnie okno; licznik okna i maksimum w osobnych zmiennych (błąd z LC 643 nie wrócił); O(n) / O(1); pytanie o API: zliczanie przez `sum()` z generatorem; styl: `highset_number_of_vowels` (literówka), `temporary_highest` dla licznika bieżącego okna, `sum([...])` zamiast generatora, `range(0, k)`, brak spacji | 0 | 2026-10-31 |
| 2026-10-31 | LC 49 Group Anagrams — powtórka | hashmapa / zbiory | brak | 5 min | OK (4/4, 7/7 ukryte, perf n=10^4: 0.019s) od pierwszego uruchomienia; kod jak 2026-10-30 — klucz `''.join(sorted(word))`, `setdefault(key, []).append(word)`; uwaga z 2026-10-30 niewprowadzona (druga pętla kopiująca grupy zamiast `list(d.values())`); po review próba `[d.values()]` → lista z jednym elementem `dict_values` — różnica `[x]` vs `list(x)` omówiona; styl: `str` zasłania builtin, `results` dla grup | 1 | wypada z rotacji (szybka ścieżka, 2026-10-31) |
| 2026-11-02 | LC 643 Maximum Average Subarray I — powtórka | sliding window | brak | 8 min | OK (3/3, 7/7 ukryte, perf n=10^5, k=5·10^4: 0.006s) od pierwszego uruchomienia; suma okna i maksimum w osobnych zmiennych, jeden indeks z `nums[i - k]` jako wypadającym; O(n) / O(k) przez wycinek; styl: `sum([x for x in nums[:k]])` zamiast `sum(nums[:k])`, `previous_total` dla sumy bieżącego okna, `highest_total/k` bez spacji | 1 | wypada z rotacji (szybka ścieżka, 2026-11-02) |
| 2026-11-02 | LC 1052 Grumpy Bookstore Owner (mock interview) | sliding window | brak | ~40 min (większość na rozmowę) | OK (4/4, 7/7 ukryte, perf n=2·10^5, minutes=10^5: 0.022s) od pierwszego uruchomienia; okno i porównanie „ze spokojem / bez” samodzielnie, O(n) / O(1); przykład najpierw źle zrozumiany (8 minut jako 8 klientów), wyjaśnione pytaniem; 1. wzór aktualizacji `customers[i] - customers[i - 3]` bez `grumpy` — brak zauważony samodzielnie przy sprawdzaniu na przykładzie, przed kodem; złożoność i trace na liczbach dopiero po wielokrotnym dopytaniu, w trace zły końcowy `result`, edge case'y tylko z niepoprawnego wejścia; styl: `actual_window`/`highest_window` dla zysku | 0 | 2026-11-03 |
| 2026-11-02 | LC 2090 K Radius Subarray Averages (celowane: ujemny indeks) | sliding window | 1 | 35 min (limit 30) | OK po własnych poprawkach po testach ukrytych (4/4, 7/7 ukryte, perf n=2·10^5, k=5·10^4: 0.013s); cel NIEZALICZONY; 1. wersja: suma każdego okna od zera, O(n · k) → timeout, przesuwanie okna wymyślone samodzielnie; po hincie 1 (indeksy) wersja przesuwająca także już poprawne pierwsze okno: `nums[i-k-1]` przy `i = k` czyta `nums[-1]` — widoczne 4/4, ukryte 4/7; wersja końcowa: pierwsze okno osobno, pętla od `k + 1`, ochrona `len(nums) < k*2+1`; O(n) / O(n) na wynik; styl: `(2*k)+1` trzy razy zamiast `window_size`, `current_window` dla sumy, `sum` przed sprawdzeniem długości, brak spacji | 0 | 2026-11-03 |
| 2026-11-02 | LC 1456 Maximum Number of Vowels in a Substring of Given Length — powtórka | sliding window | brak | 14 min | OK (6/6, 7/7 ukryte, perf len(s)=10^5, k=5·10^4: 0.011s) od pierwszego uruchomienia; inna wersja niż 2026-10-30: jedna pętla z `end >= k` i `end >= k - 1` (szkielet pokazany w review LC 2090 tego samego dnia, więc to przeniesienie, a nie samodzielny dowód na ujemny indeks); O(n) / O(1); błędy z 2026-10-30 nie wróciły; drobiazg: `range(len(s))` zamiast `enumerate(s)` | 1 | wypada z rotacji (szybka ścieżka, 2026-11-02) |
| 2026-11-02 | LC 1423 Maximum Points You Can Obtain from Cards (celowane: ujemny indeks) | sliding window | 2 | 30 min | OK po poprawkach (5/5, 7/7 ukryte, perf n=2·10^5, k=10^5: 0.013s); pomysł z przesuwaniem okna przez koniec tablicy samodzielnie; cel NIEZALICZONY; 1. wersja: `while r > r-k` zawsze prawdziwe → `IndexError`; liczba przesunięć oszacowana jako `2*k-1` zamiast `k`; `l -= 1` przed odczytem → zła karta wypada, a przy `i = k` odczyt `cardPoints[-1]` (`got=14`, expected=12); problem z `-1` zauważony samodzielnie, poprawka po pytaniu o wartości `l`; hint formalnie 1, ale podane: pętla nigdy się nie kończy, liczba ruchów, kolumna „co powinno wypaść” — zapisane jako 2; O(k) / O(k) przez listę w `sum`; styl: `sum([...])` zamiast `sum(cardPoints[:k])`, zbędne `l` zamiast `k - i`, `current_window`/`highest_window` dla sum | 0 | 2026-11-03 |
| 2026-11-03 | LC 345 Reverse Vowels of a String — nowe zadanie (powtórka nr 2 dla LC 415) | tablice + two pointers | 2 | — | OK po hincie 2 (5/5, 7/7 ukryte, perf n=3·10^5: 0.017s); dwa wskaźniki z końców, po jednym kroku na iterację, bez wewnętrznych `while`, więc każdy odczyt chroniony przez `left < right`; O(n) / O(n) przez listę znaków; przed hintem: brak przecinka `'o' 'u'` w zbiorze samogłosek, warunek czytał dwa razy `right`, a `left` wcale; styl: `s_list`, spacja na końcu linii | 2 | 2026-12-03 (powtórka nr 3 dla LC 415) |
| 2026-11-03 | LC 1493 Longest Subarray of 1's After Deleting One Element (celowane: ujemny indeks) | sliding window | 4 | — | NIEUDANA — hint 2, potem hint 4 przy pustym pliku, bez własnego kodu; zamknięte na prośbę (gorszy dzień), recall przeniesiony na powtórkę; cel niesprawdzony; nie liczy się do licznika wzorca do czasu napisania rozwiązania | 0 | 2026-11-04 |
| 2026-11-04 | LC 1052 Grumpy Bookstore Owner — powtórka | sliding window | brak | 14 min | OK (4/4, 7/7 ukryte, perf n=2·10^5, minutes=10^5: 0.024s) od pierwszego uruchomienia; pierwsze okno osobno, przesuwanie od `minutes`, więc `i-minutes` nie jest ujemne (ten sam kod co na mocku, słaby dowód na ujemny indeks); O(n) / O(1); `zip` zamiast `range(len(...))`; pytanie o składnię `x if warunek else y` (nie hint); styl: `max_window`/`active_window` dla sum, `total_sum` dla minut bez złego humoru, brak spacji | 1 | wypada z rotacji (szybka ścieżka, 2026-11-04) |
| 2026-11-04 | LC 209 Minimum Size Subarray Sum (celowane: ujemny indeks) | sliding window | 3 | 50 min (limit 30) | OK po hincie 3 (7/7, 8/8 ukryte, perf n=10^5: 0.012s); nie liczy się do 2 zadań z oknem zmiennej długości bez hinta 3–4 (wyjątek z sekcji 3); 1. wersja: `left = right` po trafieniu (pomija krótsze okna, wcześniej pętla nieskończona); po hincie 1 samodzielnie „przesuń `left` o 1”; `minimal_sub_array = difference` bez `min` — przeszło pierwsze testy ukryte, złapane dopiero dopisanym `test_7`; suma okna od zera → timeout, linia wskazana samodzielnie i suma przeniesiona na przyrosty; `right += 1` + `nums[right]` → `IndexError`, `- 1` w warunku pętli pomijało końcowe okna; wartość startowa `999` przy n do 10^5 → `got=0`; po hincie 2 i 3 wersja końcowa: `for` po prawym końcu, `while` skracający okno, start `len(nums) + 1`; O(n) / O(1); ujemny indeks nie wystąpił (także w wersji sprzed hintu 3: `left += 1`, potem `nums[left-1]`); styl: `i` dla prawego końca, `window_length` dla najlepszej długości | 0 | 2026-11-05 |
| 2026-11-04 | LC 2090 K Radius Subarray Averages — powtórka | sliding window | brak | 10 min | OK (4/4, 7/7 ukryte, perf n=2·10^5, k=5·10^4: 0.018s) od pierwszego uruchomienia; jednopętlowa wersja z review 2026-11-02 odtworzona z pamięci: `i >= window_size` chroni odczyt, więc ujemny indeks nie wystąpił (słaby dowód, kod znany); O(n) / O(n) na wynik; styl: `new_array`, brak spacji w `i-k` | 1 | wypada z rotacji (szybka ścieżka, 2026-11-04) |
| 2026-11-04 | LC 3 Longest Substring Without Repeating Characters | sliding window | 3 | 50 min (limit 30) | OK po hincie 3 (5/5, 8/8 ukryte, perf 2·10^5 znaków: 0.032s; dodatkowo 0 błędów względem brute force na 9841 napisach z `abc`); nie liczy się do 2 zadań z oknem zmiennej długości bez hinta 3–4 (wyjątek z sekcji 3); 1. wersja w 10 min: słownik i `clear()` przy powtórce → `pwwkew` zwraca 2, przyczyna i potrzeba ruchomego lewego końca rozpoznane samodzielnie; po hincie 1 reguła „`left` tuż za poprzednim wystąpieniem” wyprowadzona samodzielnie na `abcb`; 2. wersja: przebudowa słownika przy każdej powtórce → timeout, `+=` sumuje pozycje, bieżący znak nie trafia do słownika → `abaac` zwraca 3, złapane dopiero dopisanym `test_7`; po hincie 2 i 3: `left = end`, `left = end - 1`, zapis tylko w `else` i długość bez `+ 1` wskazane na pytanie „co mam źle”; wersja końcowa: `znak → ostatni indeks`, warunek `>= left`, jedno przypisanie w każdym kroku; O(n) / O(min(n, alfabet)); styl: `total` dla najlepszej długości, `(end- left + 1)` | 0 | 2026-11-05 |
| 2026-11-05 | LC 1423 Maximum Points You Can Obtain from Cards — powtórka | sliding window | brak | ~6 min (szkielet < 1 min, 5 min poprawki) | OK po własnej poprawce (5/5, 7/7 ukryte, perf n=2·10^5, k=10^5: 0.013s); poprawka granicy pętli `range(1, window + 1)` bez hinta; `cardPoints[-i]` i `cardPoints[window - i]` bez złego odczytu `[-1]` (słaby dowód, kod podobny do wersji po review); bez osobnej zmiennej `l`; O(k) / O(k) przez listę w `sum`; styl: `actual` zamiast `current`, zbędny alias `window = k`, `sum([...])` zamiast `sum(cardPoints[:k])` | 1 | wypada z rotacji (szybka ścieżka, 2026-11-05) |
| 2026-11-05 | LC 1695 Maximum Erasure Value (celowane: stan okna liczony od zera) | sliding window | 1 | ~35 min (limit 30) | OK po poprawce (5/5, 8/8 ukryte, perf n=10^5: 0.031s; 0 błędów względem brute force na 21844 małych tablicach); liczy się jako 1. z 2 zadań z wyjątku z sekcji 3; cel zaliczony — liczenie okna od zera odrzucone samodzielnie jeszcze przed hintem 1, odejmowane tylko elementy, które wypadają; po pytaniach sam: osobne `current` i `max_value`, przy skoku `left` wypada kilka elementów, każdy element wypada najwyżej raz, więc O(n); 1. wersja przeszła 7/7 pierwotnych testów ukrytych, ale bez sprawdzenia, czy zapisana pozycja jest w oknie, `left` cofał się (616 błędów na 21844 tablicach); luka w moich testach, dopisany `test_7`; warunek `left <= already_seen[num]` po pytaniu wprost o to miejsce (słabszy dowód); O(n) / O(d), d = liczba różnych wartości; styl: `i` w generatorze przesłania `i` z pętli, spacje na końcu linii; wersja ze zbiorem i `while` omówiona w review | 0 | 2026-11-06 |
| 2026-11-05 | LC 925 Long Pressed Name — nowe zadanie (powtórka nr 3 dla LC 125) | tablice + two pointers | 2 | 30 min (limit 15) | OK po poprawkach po testach ukrytych (6/6, 8/8 ukryte, perf 2·10^5 grup: 0.077s; 0 błędów względem brute force na 15748 parach); 1. wersja 4/7: pętla tylko po `name` → `IndexError` przy krótszym `typed`, `return True` bez sprawdzenia reszty; `typed_pointer > 0` od początku chroniło przed `typed[-1]`; po hincie 1 warunek pętli i koniec `name` w `return`, po hincie 2 pętla końcowa i ochrona końca napisu w obu `while`; `("ab", "aa")` → `IndexError` przeszło 7/7 pierwotnych testów ukrytych — luka w moich testach, dopisany `test_7`; O(n + m) / O(1); wersja z jedną pętlą `for` pokazana w review; styl: zduplikowane pętle, `> len(typed) - 1`, wcięcie | 3 | wypada z rotacji (po 3. powtórce, 2026-11-05) |
| 2026-11-05 | LC 1208 Get Equal Substrings Within Budget (celowane: górna granica `range`, stan po wyjściu z pętli) | sliding window | 3 | 45 min (limit 30) | OK po hincie 3 (6/6, 8/8 ukryte, perf n=10^5: 0.024s; 0 błędów względem brute force na 465003 wejściach); nie liczy się do 2 zadań z oknem zmiennej długości bez hinta 3–4 (wyjątek z sekcji 3); treść najpierw źle zrozumiana (budżet na literę, fragmenty na różnych pozycjach), wyjaśnione pytaniami przed kodem; po hincie 1 „usuwaj od początku, aż koszt wróci do budżetu” samodzielnie; 1. wersja: bieżąca litera nie trafia do okna w `else`, `<` zamiast `<=`, potem `>=` zamiast `>` → `IndexError`; po hincie 2 i 3 przebudowa; `left += 1` przed odczytem kosztu → `IndexError`, kolejność linii podana wprost; cele bez błędu, ale po hincie 3 i przy `enumerate` (słabszy dowód); O(n) / O(1); styl: `actual_cost`, wcięcie 6 spacji, `best=max(...)` bez spacji | 0 | 2026-11-06 |
| 2026-11-06 | LC 680 Valid Palindrome II — nowe zadanie (powtórka nr 3 dla LC 11) | tablice + two pointers | brak | 15 min (limit 15) | NIEUDANA — widoczne 5/5, ukryte 8/9 po dwóch poprawkach; 1. wersja: przy niezgodności zawsze pominięcie z prawej (`deeee` → False); 2. wersja: wybór strony po jednym porównaniu `s[left+1] == s[right]`, a przy pominięciu z lewej bez `skipped = True` → kilka usunięć (`ababb` → True); 3. wersja: flaga ustawiana w obu gałęziach, ale strona nadal wybierana po jednym porównaniu (`abbab`, `abcbab` → False; 1356 błędów względem brute force); pierwotne ukryte 7/7 przeszły z błędem — luka w moich testach, dopisane `test_7` i `test_8`; bez hinta (tylko wskazanie przypadków do prześledzenia); styl: `skipped == False` powtórzone w zagnieżdżonych warunkach, `right-1 > 0` | 3 | 2026-11-07 (LC 680 od nowa; czeka do końca wyjątku z sekcji 3, razem z LC 11 i LC 202) |
| 2026-11-06 | LC 904 Fruit Into Baskets (mock interview) | sliding window | 1 | ~45 min (większość na rozmowę) | OK (5/5, 7/7 ukryte, perf n=10^5: 0.016s; 0 błędów względem brute force na 87381 tablicach) od pierwszego uruchomienia; liczy się jako 2. z 2 zadań z wyjątku z sekcji 3; trzy pytania doprecyzowujące (kolejność, in place, dodatkowe struktury); słownik „typ → ostatni indeks” samodzielnie; reguła usuwania najpierw jako „pierwszy widziany element” (błędna), po hincie 1 „typ z najmniejszym ostatnim indeksem, `left` = ten indeks + 1, usuń ze słownika”; trace `[1, 2, 1, 2, 3]` z wartościami, `abs(left - i)` poprawione samodzielnie na `i - left + 1`; O(n) czasu, pamięć najpierw O(n), poprawione na O(1) po pytaniu; drobne pomyłki w trace (`1:3`, `b = 2`); uzasadnienie poprawności opisem mechaniki; styl: `lowest_number` dla typu owocu, `num`, `(i-left+1)` | 0 | 2026-11-07 |
| 2026-11-09 | LC 1493 Longest Subarray of 1's After Deleting One Element — powtórka (od zera; seria powtórek z sekcji 3, 1/5) | sliding window | 1 | 23 min | OK (6/6, 7/7 ukryte, perf n=2·10^5: 0.018s; 0 błędów względem brute force na 32766 tablicach); okno z najwyżej jednym zerem, przy drugim zerze `left` tuż za poprzednim zerem, O(n) / O(1); 1. wersja 0/6: `is_zero_skipped == True` (porównanie zamiast przypisania) → flaga nigdy nie ustawiona, pozycja pierwszego zera niezapisywana, `- int(is_zero_skipped)` pomijało obowiązkowe usunięcie przy samych jedynkach; po hincie 1 (trace flagi i „skąd znasz pozycję poprzedniego zera”) zapis pozycji przy pierwszym zerze, wydruk flagi i poprawka `=`, reguła „zawsze usuń jeden” zauważona samodzielnie → `i - left` bez przypadku specjalnego; po review wersja bez flagi (`last_zero = -1`, jedna gałąź), 1. próba ze startem `len(nums) + 1` → 5/6, poprawione na `-1`; styl: `occurence`, `== False`, `(i - left )`; nie liczy się do licznika wzorca (powtórka) | 1 | 2026-11-16 |
| 2026-11-09 | LC 209 Minimum Size Subarray Sum — powtórka (seria powtórek z sekcji 3, 2/5) | sliding window | brak | 25 min (z poprawkami) | OK po własnych poprawkach (7/7, 8/8 ukryte, perf n=10^5: 0.013s; 0 błędów względem brute force na 109220 małych wejściach); 1. wersja: okno jako osobna lista, `del current_window[left]` z indeksem z `nums` → usuwany zły element, potem `IndexError`; przyczyna znaleziona samodzielnie po wydruku `left` i zawartości listy (nie hint), poprawka `remove(nums[left])`; 2. wersja 7/8 ukryte: `sum(current_window)` w warunku `while` + `remove` z początku listy → O(n · k), timeout; po pytaniu „ile kosztuje jedna iteracja” suma przyrostowa bez listy; wersja końcowa jak 2026-11-04 po hincie 3, tym razem bez hinta: `for` po prawym końcu, `while` skracający okno, start `len(nums) + 1`; O(n) / O(1); styl: `actual_value` dla sumy okna, `i-left+1`; nie liczy się do licznika wzorca (powtórka) | 1 | 2026-11-16 |

*Przykład wypełnienia:*
`2026-09-11 | Two Sum | hashmapa | 1 | 18 min | OK | 0 | 2026-09-12`

---

## 7. Słabe punkty (backlog błędów)

Zapisuję konkretne, powtarzalne błędy — nie „nie umiem DP", tylko „mylę warunek przy while left < right".

| Błąd | Ile razy | Ostatnio | Status |
| --- | --- | --- | --- |
| Rozwiązuję zadanie two-pointers bez użycia two pointers (dodatkowa pamięć O(n) tam, gdzie wystarczy O(1)) | 1 | 2026-09-18 | aktywny |
| Warunek stopu pętli oparty na równości (`left != right`) zamiast na relacji (`left < right`) — wskaźniki mijają się i pętla nie kończy się (2026-10-28, mock LC 1679: „pętla kończy się, gdy left wskaże to samo pole co right”, przy przesuwaniu obu wskaźników naraz; poprawione samodzielnie po prośbie o trace `[1, 4]`, przed kodem; 2026-10-29, LC 202 (celowane): warunek stopu czekał, aż wróci liczba startowa — w cyklu, który jej nie zawiera, nigdy nie wraca; stop musi być „cokolwiek się powtórzyło”, a nie „wróciła konkretna wartość”) | 4 | 2026-10-29 | przepracowany (2026-10-29, LC 128 — po hincie 3, słabszy dowód) |
| Mieszanie konwencji `right` = ostatni indeks vs. pozycja za końcem w obrębie jednej funkcji (Sort Colors: `zero_end_index` wyłączny, `two_start_index` = ostatni nieobejrzany → `<` zamiast `<=`, element pominięty) | 2 | 2026-10-11 | aktywny |
| W zadaniach typu „pole między dwoma punktami" liczy iloczyn samych wartości zamiast min(wartość) * odległość (szerokość) między indeksami | 1 | 2026-09-22 | aktywny |
| Priorytet operatorów: pisze `a * b - c` zamiast `a * (b - c)` przy łączeniu mnożenia z odejmowaniem — brakujący nawias, wyłapane przez test widoczny | 1 | 2026-09-23 | aktywny |
| Nazewnictwo zmiennych nieadekwatne do znaczenia (np. `diff`/`temp_diff` dla pola powierzchni, `sum` zasłaniające builtin, `white_color_end_index` dla zer i `iterator` w Sort Colors — nie poprawione mimo uwagi; 2026-10-11: znowu `iterator`, `two_start_index` wskazuje pozycję przed dwójkami; 2026-10-13: `end_of_first_array` dla ruchomego indeksu odczytu, `already_sorted` dla pozycji zapisu, „iterator” w rozmowie; 2026-10-14: `end_of_s` dla ruchomego indeksu, `comparator`; 2026-10-15: `summary_of_three_numbers` dla sumy; 2026-10-16: `sorted_numbers` dla pozycji zapisu; 2026-10-19: `lowest_number` dla najmniejszej wartości bezwzględnej, `comparator` dla indeksu odczytu w Sort Colors — drugi raz to samo słowo; 2026-10-21: `sum` znowu zasłania builtin, `first_number`/`second_number` dla cyfr; 2026-11-02, mock LC 1052: `actual_window`/`highest_window` dla zysku, „actual” zamiast „current”; 2026-11-06, mock LC 904: `lowest_number` dla typu owocu z najmniejszym ostatnim indeksem, `num` dla owocu) — mylące na code review, wraca mimo wcześniejszego feedbacku | 14 | 2026-11-06 | styl |
| Po trafieniu nie przesuwa wskaźników (albo liczy nowy indeks i nie przypisuje go z powrotem do `left`/`right`) → pętla nieskończona | 2 | 2026-10-06 | aktywny |
| Zakłada złą kolejność po `sort()` (myśli malejąco, Python sortuje rosnąco) → odwrócone ruchy wskaźników | 1 | 2026-10-06 | aktywny |
| Pomijanie duplikatów stałym skokiem (`+= 2`) zamiast pętli `while` po równych wartościach | 1 | 2026-10-06 | aktywny |
| Ujemny indeks w Pythonie: `nums[i - 1]` przy `i = 0` czyta ostatni element zamiast „nic” (2026-10-13: czytanie `nums1[idx]` po wyczerpaniu tablicy, idx = -1 — cicho zły wynik, nie błąd; 2026-10-15: `s[read_s]` przy `read_s = -1`, gdy skończył się tylko jeden napis; 2026-10-21: `nums2[nums2_reader]` przy `nums2_reader = -1` — `IndexError` dla pustego `nums2`, cicho zły odczyt w pozostałych; 2026-10-30: LC 1456 `range(k - 1, ...)` → `s[end - k]` = `s[-1]` w 1. iteracji, wynik cicho zawyżony; 2026-11-02: LC 2090 (celowane) `nums[i-k-1]` przy `i = k` → `nums[-1]`, bo pętla przesuwała już poprawne pierwsze okno; widoczne testy przeszły; 2026-11-02: LC 1423 (celowane) `l -= 1` przed odczytem → `cardPoints[-1]` zamiast `cardPoints[0]` przy `i = k`) | 8 | 2026-11-02 | przepracowany (2026-11-04, LC 209 — po hincie 3, słabszy dowód) |
| Zanegowany warunek `while` (`not x < right`) — pisze warunek stopu zamiast warunku kontynuacji, pętla nie rusza → pętla nieskończona wyżej (2026-10-13: przy odwróceniu gałęzi zanegował jedną część warunku, ale zostawił `and` zamiast `or` — de Morgan; 2026-10-15: „pętla ma się skończyć, gdy oba się skończą” zapisane jako `while a >= 0 and b >= 0`) | 3 | 2026-10-15 | przepracowany (2026-10-21, LC 415) |
| Literówka w porównaniu: element porównany sam ze sobą (`nums[t] == nums[t]`) — warunek zawsze prawdziwy (2026-11-03: LC 345 `s_list[right] in vowels and s_list[right]` — dwa razy `right`, `left` niesprawdzony) | 2 | 2026-11-03 | aktywny |
| `while left <= right` tam, gdzie wskaźniki muszą wskazywać różne elementy — ten sam element użyty dwa razy | 1 | 2026-10-07 | aktywny |
| `continue` na końcu ciała pętli zamiast na początku — pominięcie niczego nie pomija (2026-10-16: `else: continue` jako ostatnia instrukcja pętli) | 2 | 2026-10-16 | aktywny |
| Wewnętrzny wskaźnik startuje od `i` zamiast `i + 1` — ten sam element użyty dwa razy w trójce | 2 | 2026-10-08 | aktywny |
| Usuwanie/wstawianie w środku listy (`pop(i)`, `insert(0, x)`, „przesuń wszystko w lewo”) w pętli — każda operacja O(n), całość O(n²); zamiast tego swap/nadpisanie O(1) (2026-10-14: kasowanie znaków przez sklejanie wycinków napisu; 2026-11-09: LC 209 okno jako osobna lista, `del`/`remove` z jej początku przy każdym skróceniu) | 4 | 2026-11-09 | aktywny |
| Wskaźnik przesuwany zawsze (albo nigdy), bez rozróżnienia, czy element pod nim jest już obejrzany (po swapie z lewej vs. z prawej) (2026-10-19: Sort Colors — `comparator += 1` po każdej gałęzi; poprawione samodzielnie po teście ukrytym; 2026-10-27: Sort Colors — ten sam błąd w 1. wersji, poprawiony samodzielnie w 2 min) | 3 | 2026-10-27 | przepracowany (2026-10-29, LC 128 — po hincie 3, słabszy dowód) |
| Pętla po indeksie z warunkiem `> 0` zamiast `>= 0` — element pod indeksem 0 nigdy nie jest obsłużony (2026-10-14: `reader_1 > 0` w warunku odczytu z nums1; 2026-10-15: `while read_s > 0` w LC 844; 2026-10-16: zbędne `if i > 0` w Move Zeroes — „na wszelki wypadek” przy pętli, która nie czyta `i - 1`; 2026-10-21: `nums1_reader > 0` w Merge Sorted Array — trzeci raz w tym zadaniu) | 5 | 2026-10-21 | przepracowany (2026-10-21, LC 415) |
| `if a < b` / `elif a > b` bez przypadku równości — przy remisie żadna gałąź się nie wykonuje, a wskaźnik zapisu i tak się przesuwa | 1 | 2026-10-13 | aktywny |
| Łatanie objawu specjalnym przypadkiem (`if m == 0: ...`) zamiast poprawienia głównej pętli, która powinna go obsłużyć (2026-10-16: osobna ścieżka „wszystkie ujemne → nadpisz od 0” w LC 977, do tego w złej kolejności; 2026-10-21: `if nums2_reader < 0: return` zamiast ochrony odczytu / warunku pętli; 2026-10-28, obserwacja bez licznika — wynik poprawny: LC 392 `if len(s) == 0` jako łatka na `return True` w gałęzi „ostatni znak” zamiast sprawdzenia stanu po pętli) | 3 | 2026-10-21 | przepracowany (2026-10-21, LC 415) |
| Źle zrozumiana treść zadania — kod pisany bez ręcznego przejścia przykładu (LC 844: `#` jako „enter”, a nie backspace); widoczne testy przeszły przypadkiem (2026-11-09: LC 1493 przeoczone, że jeden element trzeba usunąć zawsze, także bez zer — `[1, 1, 1]` → 3 zamiast 2; widoczny test to pokazywał) | 2 | 2026-11-09 | aktywny |
| Zduplikowany kod dla dwóch wejść zamiast funkcji pomocniczej → błąd kopiuj-wklej (druga pętla czyta `s` zamiast `t`) | 1 | 2026-10-14 | aktywny |
| Martwa gałąź: wewnętrzny `if` sprzeczny z warunkiem zewnętrznym (`if ... and reader_s > 0:` → w środku `if reader_s == 0:`; 2026-10-21: `elif nums2_reader < 0` po `if nums2_reader < 0 or ...`) | 2 | 2026-10-21 | aktywny |
| W warunku z `and` najpierw odczyt elementu, potem sprawdzenie granic (`while nums[l] == nums[l - 1] and l < r`) — przy innych danych odczyt poza zakresem; granice zawsze pierwsze | 1 | 2026-10-15 | aktywny |
| Uzasadnienie poprawności zastępowane opisem mechaniki (kierunek zmiany sumy, brak wyjścia poza zakres) zamiast argumentu, dlaczego odrzucony element nie może należeć do rozwiązania (2026-10-20, mock LC 881: brak argumentu, dlaczego parowanie najlżejszego z najcięższym jest bezpieczne — mimo trzech pytań; na pytanie „uzasadnij” odpowiedź „masz rację” i zmiana podejścia na inne; 2026-10-27, powtórka LC 167: „na lewo od right są mniejsze, szukamy mniejszej” — kierunek ruchu zamiast argumentu, że right nie ma już żadnej pary; 2026-10-28, mock LC 1679: argument dla „za duże” tym razem poprawny po jednym pytaniu, ale dla „trafienie → paruj od razu” tylko „nie ma sensu trzymać najmniejszej” — bez „partner najmniejszej musi mieć wartość k − a, więc każdy jest wymienny”; 2026-11-06, mock LC 904: „last element will always be in last subarray so it won't jump ahead” — bez argumentu, że każde okno kończące się w `i` i zawierające ostatnie wystąpienie usuwanego typu ma trzy typy) | 6 | 2026-11-06 | komunikacja |
| Dwa przypisania do komórek, które mogą być tą samą komórką (`nums[w] = nums[i]; nums[i] = 0` przy `w == i`) — drugie nadpisuje pierwsze; sprawdzić przypadek „ten sam indeks” albo użyć zamiany | 1 | 2026-10-16 | aktywny |
| Złożoność kroków wykonywanych po kolei liczona jako iloczyn (O(n) pętla + sort → „O(n · n log n)”) zamiast sumy; mnoży się tylko przy zagnieżdżeniu | 1 | 2026-10-16 | aktywny |
| Wywołanie metody z nawiasami kwadratowymi (`results.append[x]` zamiast `results.append(x)`) — `TypeError: 'builtin_function_or_method' object is not subscriptable`; ~8 min szukania — komunikat wskazuje linię i typ obiektu, warto czytać go od razu | 1 | 2026-10-19 | aktywny |
| Obejście ograniczenia z treści zamiast zrozumienia jego celu (LC 415: zakaz `int(num1)` → ręczna zamiana całego napisu na int; formalnie zgodne, merytorycznie to samo i O(n²)) | 1 | 2026-10-21 | aktywny |
| Stan pozostały po wyjściu z pętli nieobsłużony (LC 415: niezerowe `carry`, gdy obie liczby się skończyły → zgubiona najstarsza cyfra; 2026-11-04: LC 3 wynik aktualizowany tylko przy powtórce → napis bez powtórek, np. `"a"`, zwraca 0; 2026-11-05: LC 925 `return True` po pętli bez sprawdzenia, co zostało w `name` i `typed`); sprawdzić, czy warunek pętli obejmuje cały stan, nie tylko indeksy | 3 | 2026-11-05 | przepracowany (2026-11-05, LC 1208 — po hincie 3, słabszy dowód) |
| Warunek `while` sprawdza zmienną, której ciało pętli nie zmienia (LC 202: `while cache.get(n, 0) == 0`, a w pętli aktualizowany `first_number`; 2026-11-02: LC 1423 `while r > r-k` — `r` po obu stronach, warunek zawsze prawdziwy) → warunek stały, pętla nieskończona albo nie rusza; po napisaniu pętli sprawdzić, czy każda zmienna z warunku jest zmieniana w ciele i czy warunek może stać się fałszywy | 2 | 2026-11-02 | aktywny |
| Lista użyta jako klucz słownika (`d[sorted(word)]` — `sorted()` zwraca listę, nawet dla napisu) → `TypeError: unhashable type: 'list'`; kluczem musi być typ niemutowalny (`str`, `tuple`) | 1 | 2026-10-30 | aktywny |
| Jedna zmienna jako stan bieżący i najlepszy wynik naraz (LC 643: `biggest_total` jako suma bieżącego okna i maksimum — gdy nowe okno gorsze, suma okna przepada i kolejne okna liczone od złej bazy); stan, który przenosi się między iteracjami, i odpowiedź trzymać w osobnych zmiennych | 1 | 2026-10-30 | aktywny |
| Zła liczba fragmentów przy szacowaniu złożoności (LC 643: okna długości k policzone jak rozłączne — `n / k` — zamiast `n − k + 1` nakładających się; 2026-11-02: LC 1423 liczba przesunięć okna oszacowana jako `2*k-1` zamiast `k`); przed szacowaniem wypisać starty na małym przykładzie | 2 | 2026-11-02 | aktywny |
| Górna granica `range` o jeden za mała (`range(k, len(s) - 1)` przy `len(s)` jako końcu wyłącznym) — ostatni element / ostatnie okno pominięte; `range` już wyklucza koniec, `- 1` odejmuje drugi raz (2026-11-04: LC 209 `while right < len(nums) - 1` — okna kończące się na ostatnim elemencie niesprawdzone, `[5]` przy `target = 5` → 0; 2026-11-05: LC 1423 granica pętli poprawiona na `range(1, window + 1)`, własna poprawka, 5 min) | 3 | 2026-11-05 | przepracowany (2026-11-05, LC 1208 — po hincie 3, `enumerate`, słabszy dowód) |
| Aktualizacja okna liczy każdy element, zamiast tylko te spełniające warunek zadania (mock LC 1052: `customers[i] - customers[i - 3]` bez `grumpy`; złapane przed kodem, przy sprawdzaniu na przykładzie) | 1 | 2026-11-02 | aktywny |
| Stan okna liczony od zera w każdym kroku (LC 2090: `sum(nums[i-k:i+k+1])` w pętli; 2026-11-04: LC 209 `sum(nums[i] for i in range(left, right+1))` w pętli; 2026-11-04: LC 3 przebudowa słownika przy każdej powtórce; 2026-11-09: LC 209 powtórka — `sum(current_window)` w warunku `while`, poprawione samodzielnie po teście wydajnościowym) → O(n · k), timeout; przed kodem policzyć koszt jednej iteracji | 4 | 2026-11-09 | aktywny |
| Opis na mocku podawany na raty: podejście bez wzoru na wynik i kosztu przesunięcia, złożoność i trace na liczbach dopiero po dopytaniu, walkthrough bez wartości zmiennych, edge case'y tylko z niepoprawnego wejścia zamiast pytań o ograniczenia na początku (2026-11-02, mock LC 1052; 2026-11-06, mock LC 904: pytania na starcie już dobre, ale reguła przesuwania `left` doprecyzowana dopiero przy trzecim pytaniu, złożoność bez uzasadnienia do dopytania, przypadki testowe bez „wszystkie równe”, najlepszego okna na brzegach i przeplatanych typów) | 2 | 2026-11-06 | komunikacja |
| Brak przecinka w literale kolekcji (LC 345: `'o' 'u'` Python skleja w `'ou'`, bez błędu) → `o` i `u` nie są w zbiorze, cicho zły wynik; dla znaków krótszy i bezpieczniejszy `set("aeiouAEIOU")` | 1 | 2026-11-03 | aktywny |
| Przesunięcie indeksu i od razu odczyt bez sprawdzenia granicy (LC 209: `right += 1`, potem `nums[right]` → `IndexError` przy ostatnim indeksie; 2026-11-05: LC 925 `typed_pointer += 1` w `while` bez sprawdzenia końca `typed`, `("ab", "aa")` → `IndexError`) | 2 | 2026-11-05 | aktywny |
| Najlepszy wynik nadpisywany ostatnim trafieniem zamiast `min`/`max` (LC 209: `minimal_sub_array = difference`; większość testów przeszła, bo ostatnie okno często było najkrótsze) | 1 | 2026-11-04 | aktywny |
| Wartość startowa jako magiczna liczba bez związku z ograniczeniami (LC 209: `999` przy n do 10^5 → prawdziwe długości nie schodzą poniżej startu, `got=0`); start wyprowadzić z danych (`len(nums) + 1`) | 1 | 2026-11-04 | aktywny |
| Lewy koniec okna przeskakuje do prawego albo okno jest kasowane w całości, zamiast przesunąć się tylko tyle, ile trzeba (LC 209: `left = right`; LC 3: `clear()`, `left = end`, `left = end - 1`) → krótsze lub późniejsze okna pominięte | 2 | 2026-11-04 | aktywny |
| Bieżący element nie trafia do stanu w jednej z gałęzi (LC 3: zapis do słownika tylko w `else`, przebudowa z `range(left, end)` bez `end`; 2026-11-05: LC 1208 w `else` koszt i długość bez bieżącej litery → usuwanie litery, której nie dodano, ujemny koszt) → nieaktualny stan i zły wynik później | 2 | 2026-11-05 | aktywny |
| `+=` zamiast `=` przy zapisie pozycji w słowniku (LC 3: `used_characters[x] += i` sumuje indeksy, a wynik wygląda jak prawidłowa pozycja) | 1 | 2026-11-04 | aktywny |
| Długość okna bez `+ 1` (LC 3: `end - left` przy obu końcach włącznie, `"a"` → 0) | 1 | 2026-11-04 | aktywny |
| Nieaktualna pozycja ze słownika cofa lewy koniec okna (LC 1695: brak sprawdzenia, czy zapisana pozycja jest w oknie; `left` wraca do tyłu, a kolejna powtórka odejmuje złe elementy; 7/7 pierwotnych testów ukrytych przeszło) | 1 | 2026-11-05 | aktywny |
| Przesunięcie wskaźnika przed odczytem elementu, który ma wypaść (2026-11-02: LC 1423 `l -= 1` przed odczytem; 2026-11-05: LC 1208 `left += 1` przed odjęciem kosztu → `IndexError`, na dłuższych napisach odjęty koszt złej litery) | 2 | 2026-11-05 | aktywny |
| Warunek budżetu niespójny na granicy (LC 1208: `<` zamiast `<=` przy dodawaniu, potem `>=` zamiast `>` w `while`) → koszt równy budżetowi traktowany jak przekroczony | 1 | 2026-11-05 | aktywny |
| Wybór jednej z dwóch możliwości po jednym lokalnym porównaniu zamiast sprawdzenia obu (LC 680: przy niezgodności najpierw zawsze pominięcie z prawej, potem strona wybierana po `s[left+1] == s[right]` — gdy pasują obie, wybór bywa zły, `abbab`) → cicho zły wynik | 1 | 2026-11-06 | aktywny |
| Flaga stanu ustawiana tylko w jednej z gałęzi (LC 680: `skipped = True` tylko przy pominięciu z prawej → pominięcie z lewej nieograniczone, `ababb` → True) | 1 | 2026-11-06 | aktywny |
| Pamięć struktury o ograniczonym rozmiarze liczona jako O(n) (mock LC 904: słownik z najwyżej 3 wpisami → podane O(n), poprawione na O(1) po pytaniu o maksymalny rozmiar) | 1 | 2026-11-06 | aktywny |
| Porównanie `==` zamiast przypisania `=` (LC 1493: `is_zero_skipped == True` — wynik porównania odrzucony, flaga nigdy nie ustawiona, Python nie zgłasza błędu) → cicho zły wynik; przy dziwnym stanie wypisać zmienną, zamiast zakładać jej wartość | 1 | 2026-11-09 | aktywny |
| Indeks z jednej struktury użyty w drugiej (LC 209: `left` jako pozycja w `nums` użyta w `del current_window[left]`, choć lista okna po każdym usunięciu zaczyna się od 0 → usuwany zły element, potem `IndexError`) | 1 | 2026-11-09 | aktywny |

---

## 8. Mock interviews

| Data | Zadanie | Problem solving | Coding | Communication | Główny feedback |
| --- | --- | --- | --- | --- | --- |
| 2026-10-15 | LC 167 Two Sum II [Medium] | 3 | 4 | 3 | Kod i podejście dobre (słownik → dwa wskaźniki, O(n)/O(1), zero błędów). Do poprawy: uzasadnienie poprawności dopiero po dopytaniu (zboczenie w duplikaty), przejście przykładu wartościami zamiast indeksami, krótka lista przypadków testowych. Plus: dobre pytania doprecyzowujące |
| 2026-10-20 | LC 881 Boats to Save People [Medium] | 3 | 4 | 2 | Podejście (sort + dwa wskaźniki) od razu i poprawne, dobry argument dla gałęzi „za ciężko”; kod czysty, 6/6 ukryte od pierwszego uruchomienia. Do poprawy: podejście opisane w połowie (brak gałęzi „pasuje” do dopytania), trace przykładu dopiero po drugiej prośbie, przy pytaniu „dlaczego to bezpieczne” zgoda z rzekomą krytyką i zmiana na gorsze podejście, uzasadnienie zachłanności nie padło. Plus: trzy sensowne pytania doprecyzowujące, poprawna złożoność pamięciowa sortowania |
| 2026-10-28 | LC 1679 Max Number of K-Sum Pairs [Medium] | 3 | 4 | 3 | Dwa trafne pytania doprecyzowujące (posortowana? in place?), podejście i złożoność przed kodem, argument dla gałęzi „za duże” poprawny po pierwszym pytaniu — wyraźna poprawa względem 2026-10-20. Kod czysty, 7/7 ukryte od pierwszego uruchomienia. Do poprawy: opis bez gałęzi „trafienie” i warunku stopu do dopytania, stop „gdy left == right” (złapany własnym trace), argument dla „trafienie” niepełny, brak walkthrough kodu na przykładzie, nie rozważona wersja O(n) bez sortowania |
| 2026-11-02 | LC 1052 Grumpy Bookstore Owner [Medium] | 3 | 4 | 2 | Okno i porównanie „ze spokojem / bez” samodzielnie, O(n) / O(1) poprawnie; od razu pytanie o niezrozumiany przykład. Brak `grumpy` w 1. wzorze aktualizacji zauważony samodzielnie po prośbie o sprawdzenie na przykładzie. Kod czysty, 7/7 ukryte od pierwszego uruchomienia, ujemny indeks nie wystąpił. Do poprawy: opis na raty (złożoność po kilku pytaniach), walkthrough bez liczb, zły końcowy `result` w trace, „grumpy is 1” w opisie przy `== 0` w kodzie, edge case'y tylko z niepoprawnego wejścia, brak pytań o ograniczenia na początku |
| 2026-11-06 | LC 904 Fruit Into Baskets [Medium] | 3 | 4 | 3 | Trzy trafne pytania doprecyzowujące na starcie (wyraźna poprawa względem 2026-11-02), słownik „typ → ostatni indeks” samodzielnie, trace z wartościami zmiennych bez dopytywania, `abs(left - i)` → `i - left + 1` poprawione samemu. Kod czysty, 7/7 ukryte i 0 błędów względem brute force od pierwszego uruchomienia. Do poprawy: reguła usuwania typu najpierw błędna („pierwszy widziany”), poprawna po hincie 1; opis na raty; pamięć O(n) zamiast O(1); drobne pomyłki w trace; brakujące przypadki testowe; uzasadnienie poprawności opisem mechaniki |

---

## 9. Notatki — wzorce własnymi słowami

Po domknięciu każdego wzorca piszę tu 3–5 zdań **z pamięci**: kiedy go rozpoznać, jaki jest szkielet kodu, jaka złożoność. Bez zaglądania nigdzie.

### 1. Tablice + two pointers

Wzorzec latwo ten zauwazyc kiedy jest posortowana tablica albo trzeba znalezc pary lub trojki elementow. Albo kiedy trzeba iterowac pare tablic z przeskakiwaniem. Czesto tez jest uzywany kiedy trzeba przesuwac elementy in place. Tez zdarza sie kiedy jest pare tablic ktore trzeba laczyc albo je porownywac, oraz laczenie tych wszytskich wczesniejszych elementow.
Zlozonosc tego algorytmu to przewaznie O(n) i O(1) pamieci. Jezeli trzeba posorotwac wczesniej tablice to jest O(n log n)
